from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.db_session import create_session
from app.db.clothes import ClothingItem
from app.db.weather import WeatherCache
from app.schemas.recommendations import RecommendationOut

router = APIRouter(prefix="/recommendations", tags=["Recommendations"])

async def get_db():
    async with create_session() as session:
        yield session


@router.get("/today", response_model=RecommendationOut)
async def get_today_recommendation(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(WeatherCache)
        .where(WeatherCache.user_id == user_id)
        .order_by(WeatherCache.fetched_at.desc())
    )
    cached = result.scalars().first()
    if not cached:
        return {"message": "Нет данных о погоде"}

    temp = cached.payload.get("main", {}).get("temp", 20)
    if temp < 5:
        band = "cold"
    elif temp < 15:
        band = "cool"
    elif temp < 25:
        band = "mild"
    else:
        band = "hot"

    # выбор подходящей одежды
    query = select(ClothingItem).where(ClothingItem.user_id == user_id)
    items = (await db.execute(query)).scalars().all()
    filtered = [i for i in items if any(s in [band, "mild", "cool"] for s in i.seasons)]

    return {"weather_band": band, "suggested_items": [i.name for i in filtered[:6]]}
