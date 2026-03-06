from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional, List
from uuid import UUID
from app.models.user import CityEnum

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: UUID
    email: EmailStr
    anonymous_username: str
    display_name: Optional[str]
    city: Optional[CityEnum]
    interests: Optional[List[str]]
    preferred_group_size: Optional[int]
    
    @field_validator('city', mode='before')
    @classmethod
    def normalize_city(cls, v):
        if isinstance(v, str):
            return v.lower()
        return v

class UserUpdate(BaseModel):
    display_name: Optional[str]
    city: Optional[CityEnum]
    interests: Optional[List[str]]
    preferred_group_size: Optional[int]
    
    @field_validator('city', mode='before')
    @classmethod
    def normalize_city(cls, v):
        if isinstance(v, str):
            return v.lower()
        return v
