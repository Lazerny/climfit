import asyncio
from app.db import db_session
from fastapi import FastAPI
from app.api.v1 import users, clothes, outfits, wear_events, weather, recommendations

app = FastAPI(title="Сlim Fit API")
app.include_router(users.router, prefix="/api/v1")
app.include_router(clothes.router, prefix="/api/v1")
app.include_router(outfits.router, prefix="/api/v1")
app.include_router(wear_events.router, prefix="/api/v1")
app.include_router(weather.router, prefix="/api/v1")
app.include_router(recommendations.router, prefix="/api/v1")


async def main():
    database_url = "postgresql+asyncpg://postgres:pGGLL8YY2@localhost:5432/climfit"
    await db_session.global_init(database_url)
    app.include_router(users.router, prefix="/api/v1")
    app.include_router(clothes.router, prefix="/api/v1")


if __name__ == "__main__":
    asyncio.run(main())
