from datetime import date
from pydantic import BaseModel, field_validator
from typing import Optional
from uuid import UUID
from app.models.availability import TimeSlotEnum, PlaceTypeEnum, AvailabilityStatusEnum

class AvailabilityCreate(BaseModel):
    available_date: date
    time_slot: TimeSlotEnum
    place_type: PlaceTypeEnum
    status: AvailabilityStatusEnum
    
    @field_validator('time_slot', 'place_type', mode='before')
    @classmethod
    def normalize_lowercase(cls, v):
        if isinstance(v, str):
            return v.lower()
        return v
    
    @field_validator('status', mode='before')
    @classmethod
    def normalize_uppercase(cls, v):
        if isinstance(v, str):
            return v.upper()
        return v

class AvailabilityOut(BaseModel):
    id: UUID
    available_date: date
    time_slot: TimeSlotEnum
    place_type: PlaceTypeEnum
    status: AvailabilityStatusEnum

class AvailabilityDelete(BaseModel):
    id: UUID
