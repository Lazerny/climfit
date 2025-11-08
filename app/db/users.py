from sqlalchemy import BigInteger, Boolean, String, Text, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .db_session import SqlAlchemyBase

class User(SqlAlchemyBase):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    name: Mapped[str] = mapped_column(String(100))
    tz: Mapped[str] = mapped_column(String(50), default="Europe/Moscow")
    default_city: Mapped[str] = mapped_column(String(100))
    premium: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    clothing_items = relationship("ClothingItem", back_populates="user", cascade="all, delete-orphan")
    outfits = relationship("Outfit", back_populates="user", cascade="all, delete-orphan")
    wear_events = relationship("WearEvent", back_populates="user", cascade="all, delete-orphan")
    tags = relationship("Tag", back_populates="user", cascade="all, delete-orphan")
