from pydantic import BaseModel
from app.db.enums import OccasionEnum, WeatherBand, LayerEnum

class OutfitItemIn(BaseModel):
    item_id: int
    layer: LayerEnum
    position: int | None = 0

class OutfitCreate(BaseModel):
    user_id: int
    name: str
    category: OccasionEnum
    weather_hints: list[WeatherBand] | None = []
    is_generated: bool | None = False
    rating: int | None = None
    items: list[OutfitItemIn]

class OutfitOut(BaseModel):
    id: int
    user_id: int
    name: str
    category: OccasionEnum
    weather_hints: list[WeatherBand] | None
    is_generated: bool
    rating: int | None

    class Config:
        orm_mode = True
