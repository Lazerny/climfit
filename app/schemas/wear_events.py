from pydantic import BaseModel
from datetime import date

class WearEventCreate(BaseModel):
    user_id: int
    date_worn: date
    outfit_id: int | None = None
    city: str
    temperature_c: float
    condition: str
    wind_ms: float
    notes: str | None = None
    items: list[int]

class WearEventOut(BaseModel):
    id: int
    user_id: int
    city: str
    temperature_c: float
    condition: str
    wind_ms: float
    date_worn: date

    class Config:
        orm_mode = True
