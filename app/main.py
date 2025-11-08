import asyncio

from fastapi import FastAPI
from app.db import db_session

app = FastAPI()


async def main():
    database_url = "postgresql+asyncpg://postgres:pGGLL8YY2@localhost:5432/climfit"
    await db_session.global_init(database_url)


if __name__ == "__main__":
    asyncio.run(main())
