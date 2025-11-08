import sqlalchemy.ext.asyncio as sa_async
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import sqlalchemy as sa

SqlAlchemyBase = declarative_base()

__factory = None


async def global_init(db_file: str):
    global __factory

    if __factory:
        return

    if not db_file or not db_file.strip():
        raise Exception("Необходимо указать файл базы данных.")

    conn_str = db_file.strip()
    print(f"Подключение к базе данных по адресу {conn_str}")

    engine = sa_async.create_async_engine(db_file, echo=False, pool_size=20, max_overflow=30,
                                          pool_recycle=60, pool_timeout=30, pool_pre_ping=True)

    __factory = sessionmaker(
        engine,
        class_=sa_async.AsyncSession,
        expire_on_commit=False
    )
    from app.db import __all_models
    async with engine.begin() as conn:
        await conn.run_sync(SqlAlchemyBase.metadata.create_all)

def create_session() -> sa_async.AsyncSession:
    global __factory
    return __factory()
