from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from bson import ObjectId


# Custom ObjectId handler for Pydantic
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")


class Skill(BaseModel):
    name: str
    value: int
    max_value: int = 100


class Candidate(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    alias: str
    display_name: str
    level: int
    rank: str
    xp: int
    max_xp: int
    skills: List[Skill]
    specialization: str
    streak_days: int
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class Mission(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    title: str
    description: str
    xp_reward: int
    skill_target: str
    completed: bool = False
    date: str  # YYYY-MM-DD

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class AnalyticsData(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    candidate_id: PyObjectId
    date: str
    xp_gained: int
    study_hours: float
    skills_snapshot: List[Skill]

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class XPUpdateRequest(BaseModel):
    xp_amount: int
    skill_affected: Optional[str] = None


class MissionCompleteRequest(BaseModel):
    mission_id: str
