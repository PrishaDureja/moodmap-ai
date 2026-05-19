from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MoodRequest(BaseModel):
    raw_input: str
    budget: Optional[int] = None
    social_mode: Optional[str] = "solo"
    lat: Optional[float] = 28.6139
    lng: Optional[float] = 77.2090

class PlaceResponse(BaseModel):
    id: int
    google_place_id: str
    name: str
    address: Optional[str]
    lat: Optional[float]
    lng: Optional[float]
    rating: Optional[float]
    price_level: Optional[int]
    photo_url: Optional[str]
    is_open: Optional[bool]
    crowd_signal: Optional[str]
    reddit_mentions: Optional[int]
    reddit_sentiment: Optional[str]
    score: Optional[float]
    why_this: Optional[str]

class FeedbackRequest(BaseModel):
    place_id: int
    mood_match: int
    vibe_right: int
    would_return: int

class RejectionRequest(BaseModel):
    place_id: int
    reason: Optional[str] = "not now"