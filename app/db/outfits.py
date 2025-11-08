from sqlalchemy import ForeignKey, String, Boolean, SmallInteger, ARRAY, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.db_session import SqlAlchemyBase
from app.db.enums import OccasionEnum, WeatherBand, LayerEnum

class Outfit(SqlAlchemyBase):
    __tablename__ = "outfits"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(100))
    category: Mapped[OccasionEnum] = mapped_column()
    weather_hints: Mapped[list[WeatherBand]] = mapped_column(ARRAY(String), default=[])
    is_generated: Mapped[bool] = mapped_column(Boolean, default=False)
    rating: Mapped[int] = mapped_column(SmallInteger, nullable=True)
    created_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="outfits")
    items = relationship("OutfitItem", back_populates="outfit", cascade="all, delete-orphan")


class OutfitItem(SqlAlchemyBase):
    __tablename__ = "outfit_items"

    outfit_id: Mapped[int] = mapped_column(ForeignKey("outfits.id", ondelete="CASCADE"), primary_key=True)
    item_id: Mapped[int] = mapped_column(ForeignKey("clothing_items.id", ondelete="CASCADE"), primary_key=True)
    layer: Mapped[LayerEnum] = mapped_column()
    position: Mapped[int] = mapped_column(default=0)

    outfit = relationship("Outfit", back_populates="items")
    item = relationship("ClothingItem", back_populates="outfits")
