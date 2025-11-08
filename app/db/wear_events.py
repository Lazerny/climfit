from sqlalchemy import ForeignKey, String, Float, Text, Date, UniqueConstraint, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.db_session import SqlAlchemyBase

class WearEvent(SqlAlchemyBase):
    __tablename__ = "wear_events"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    date_worn: Mapped[str] = mapped_column(Date)
    outfit_id: Mapped[int] = mapped_column(ForeignKey("outfits.id", ondelete="SET NULL"), nullable=True)
    city: Mapped[str] = mapped_column(String(100))
    temperature_c: Mapped[float] = mapped_column(Float)
    condition: Mapped[str] = mapped_column(String(100))
    wind_ms: Mapped[float] = mapped_column(Float)
    notes: Mapped[str] = mapped_column(Text, nullable=True)
    created_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    __table_args__ = (UniqueConstraint("user_id", "date_worn", "outfit_id"),)

    user = relationship("User", back_populates="wear_events")
    outfit = relationship("Outfit")
    items = relationship("WearEventItem", back_populates="event", cascade="all, delete-orphan")


class WearEventItem(SqlAlchemyBase):
    __tablename__ = "wear_event_items"

    event_id: Mapped[int] = mapped_column(ForeignKey("wear_events.id", ondelete="CASCADE"), primary_key=True)
    item_id: Mapped[int] = mapped_column(ForeignKey("clothing_items.id", ondelete="CASCADE"), primary_key=True)

    event = relationship("WearEvent", back_populates="items")
