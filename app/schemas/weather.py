from pydantic import BaseModel
from typing import Any

class WeatherOut(BaseModel):
    payload: Any
