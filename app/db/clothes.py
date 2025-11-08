from sqlalchemy import ForeignKey, String, Integer, Boolean, Text, ARRAY, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.db_session import SqlAlchemyBase
from app.db.enums import SeasonEnum, StyleEnum, OccasionEnum, LayerEnum, StatusEnum

class ClothingItem(SqlAlchemyBase):
    __tablename__ = "clothing_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(100))
    type: Mapped[str] = mapped_column(String(100))
    subtype: Mapped[str] = mapped_column(String(100), nullable=True)
    layer: Mapped[LayerEnum] = mapped_column()
    color_main: Mapped[str] = mapped_column(String(50), nullable=True)
    color_accent: Mapped[str] = mapped_column(String(50), nullable=True)
    seasons: Mapped[list[SeasonEnum]] = mapped_column(ARRAY(String))
    styles: Mapped[list[StyleEnum]] = mapped_column(ARRAY(String), default=[])
    occasions: Mapped[list[OccasionEnum]] = mapped_column(ARRAY(String), default=[])
    size_label: Mapped[str] = mapped_column(String(50))
    brand: Mapped[str] = mapped_column(String(100), nullable=True)
    material: Mapped[str] = mapped_column(String(100), nullable=True)
    warmth: Mapped[int] = mapped_column(Integer)
    waterproof: Mapped[bool] = mapped_column(Boolean, default=False)
    windproof: Mapped[bool] = mapped_column(Boolean, default=False)
    hood: Mapped[bool] = mapped_column(Boolean, default=False)
    is_favorite: Mapped[bool] = mapped_column(Boolean, default=False)
    status: Mapped[StatusEnum] = mapped_column(default=StatusEnum.available)
    photo_url: Mapped[str] = mapped_column(Text, nullable=True)
    notes: Mapped[str] = mapped_column(Text, nullable=True)
    wear_count: Mapped[int] = mapped_column(Integer, default=0)
    last_worn_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True))
    created_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="clothing_items")
    outfits = relationship("OutfitItem", back_populates="item", cascade="all, delete-orphan")
    tags = relationship("ClothingItemTag", back_populates="item", cascade="all, delete-orphan")
