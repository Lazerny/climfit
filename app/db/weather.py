from sqlalchemy import ForeignKey, String, JSON, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.db_session import SqlAlchemyBase

class WeatherCache(SqlAlchemyBase):
    __tablename__ = "weather_cache"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    city: Mapped[str] = mapped_column(String(100))
    kind: Mapped[str] = mapped_column(String(20))  # 'current' | 'forecast'
    payload: Mapped[dict] = mapped_column(JSON)
    fetched_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())
