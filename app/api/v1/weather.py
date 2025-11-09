import httpx
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_session import create_session
from app.db.weather import WeatherCache
from app.schemas.weather import WeatherOut

router = APIRouter(prefix="/weather", tags=["Weather"])

OPENWEATHER_API_KEY = "YOUR_API_KEY_HERE"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

async def get_db():
    async with create_session() as session:
        yield session


@router.get("/current", response_model=WeatherOut)
async def get_current_weather(city: str, user_id: int, db: AsyncSession = Depends(get_db)):
    # проверяем кэш
    result = await db.execute(
        select(WeatherCache)
        .where(WeatherCache.city == city)
        .where(WeatherCache.kind == "current")
        .where(WeatherCache.user_id == user_id)
        .order_by(WeatherCache.fetched_at.desc())
    )
    cached = result.scalars().first()
    if cached and (datetime.utcnow() - cached.fetched_at).total_seconds() < 3600:
        return cached.payload

    # запрашиваем из API
    url = f"{BASE_URL}?q={city}&units=metric&appid={OPENWEATHER_API_KEY}&lang=ru"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url)
        if resp.status_code != 200:
            raise HTTPException(status_code=400, detail="City not found")
        data = resp.json()

    # кэшируем
    new_cache = WeatherCache(user_id=user_id, city=city, kind="current", payload=data)
    db.add(new_cache)
    await db.commit()

    return data
