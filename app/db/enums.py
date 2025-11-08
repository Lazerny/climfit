import enum

class SeasonEnum(str, enum.Enum):
    winter = "winter"
    spring = "spring"
    summer = "summer"
    autumn = "autumn"

class StyleEnum(str, enum.Enum):
    casual = "casual"
    sport = "sport"
    smart = "smart"
    business = "business"
    outdoor = "outdoor"
    party = "party"

class OccasionEnum(str, enum.Enum):
    everyday = "everyday"
    walk = "walk"
    gym = "gym"
    restaurant = "restaurant"
    office = "office"
    date = "date"
    travel = "travel"

class LayerEnum(str, enum.Enum):
    base = "base"
    mid = "mid"
    outer = "outer"
    bottom = "bottom"
    footwear = "footwear"
    accessory = "accessory"
    headwear = "headwear"
    handwear = "handwear"
    socks = "socks"

class StatusEnum(str, enum.Enum):
    available = "available"
    laundry = "laundry"
    repair = "repair"
    archived = "archived"

class WeatherBand(str, enum.Enum):
    cold = "cold"
    cool = "cool"
    mild = "mild"
    warm = "warm"
    hot = "hot"
    rain = "rain"
    snow = "snow"
    windy = "windy"

class SensitivityEnum(str, enum.Enum):
    cold_sensitive = "cold_sensitive"
    normal = "normal"
    heat_sensitive = "heat_sensitive"
