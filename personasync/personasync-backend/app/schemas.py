from pydantic import BaseModel, EmailStr
from typing import List, Optional

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    name: str
    class Config:
        from_attributes = True

class PersonalityIn(BaseModel):
    openness: float
    conscientiousness: float
    extraversion: float
    agreeableness: float
    neuroticism: float

class PersonalityOut(PersonalityIn):
    id: int
    user_id: int
    class Config:
        from_attributes = True

class SkillIn(BaseModel):
    name: str
    level: int

class SkillOut(SkillIn):
    id: int
    user_id: int
    class Config:
        from_attributes = True

class AvailabilityIn(BaseModel):
    day: str
    slot: str
    available: int

class AvailabilityOut(AvailabilityIn):
    id: int
    user_id: int
    class Config:
        from_attributes = True

class MatchRequest(BaseModel):
    team_size: int = 4
    weights: Optional[dict] = None  # {skills:0.4, personality:0.4, availability:0.2}
