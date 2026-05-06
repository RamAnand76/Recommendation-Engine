from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class FreelancerBase(BaseModel):
    name: str
    rating: float
    is_new: bool

    class Config:
        from_attributes = True

class GigBase(BaseModel):
    id: int
    title: str
    description: str
    category: str
    price: float
    is_boosted: bool

class GigResponse(GigBase):
    freelancer: FreelancerBase
    discovery_score: float

    class Config:
        from_attributes = True

class SuggestionResponse(BaseModel):
    context: str
    results: List[GigResponse]
    count: int
