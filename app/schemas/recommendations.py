from pydantic import BaseModel

class RecommendationOut(BaseModel):
    weather_band: str | None = None
    suggested_items: list[str] | None = []
    message: str | None = None
