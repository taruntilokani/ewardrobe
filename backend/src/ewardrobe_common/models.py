from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, HttpUrl


class Privacy(str, Enum):
    PUBLIC = "public"
    PRIVATE = "private"
    FOLLOWERS = "followers"


class ClothingCategory(str, Enum):
    TOP = "top"
    BOTTOM = "bottom"
    DRESS = "dress"
    OUTERWEAR = "outerwear"
    FOOTWEAR = "footwear"
    ACCESSORY = "accessory"


class APIMessage(BaseModel):
    message: str
    service: str


class UserProfile(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    display_name: str
    privacy: Privacy = Privacy.PRIVATE
    preferred_styles: list[str] = []


class ClothingItem(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    category: ClothingCategory
    colors: list[str] = []
    brand: str | None = None
    image_url: HttpUrl | None = None
    favorite: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)


class OutfitRecommendationRequest(BaseModel):
    occasion: str = "daily"
    weather: str | None = None
    style_preferences: list[str] = []


class OutfitRecommendation(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    title: str
    score: float = Field(ge=0, le=1)
    rationale: list[str]
    item_ids: list[UUID] = []

