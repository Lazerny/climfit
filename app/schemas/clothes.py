from pydantic import BaseModel
from app.db.enums import SeasonEnum, StyleEnum, OccasionEnum, LayerEnum, StatusEnum

class ClothingBase(BaseModel):
    name: str
    type: str
    subtype: str | None = None
    layer: LayerEnum
    seasons: list[SeasonEnum]
    styles: list[StyleEnum] = []
    occasions: list[OccasionEnum] = []
    warmth: int | None = None
    waterproof: bool = False
    windproof: bool = False
    hood: bool = False
    is_favorite: bool = False
    status: StatusEnum = StatusEnum.available

class ClothingCreate(ClothingBase):
    user_id: int

class ClothingOut(ClothingBase):
    id: int

    class Config:
        orm_mode = True
