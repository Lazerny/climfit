from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.db_session import SqlAlchemyBase

class Tag(SqlAlchemyBase):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(100))
    __table_args__ = (UniqueConstraint("user_id", "name", name="uq_tag_user_name"),)

    user = relationship("User", back_populates="tags")
    items = relationship("ClothingItemTag", back_populates="tag", cascade="all, delete-orphan")


class ClothingItemTag(SqlAlchemyBase):
    __tablename__ = "clothing_item_tags"

    item_id: Mapped[int] = mapped_column(ForeignKey("clothing_items.id", ondelete="CASCADE"), primary_key=True)
    tag_id: Mapped[int] = mapped_column(ForeignKey("tags.id", ondelete="CASCADE"), primary_key=True)

    item = relationship("ClothingItem", back_populates="tags")
    tag = relationship("Tag", back_populates="items")
