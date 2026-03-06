
import uuid
from sqlalchemy import Column, String, Integer, Enum as SAEnum, ForeignKey, Date
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base
import enum

class TimeSlotEnum(str, enum.Enum):
    morning = "morning"
    noon = "noon"
    evening = "evening"
    night = "night"

class PlaceTypeEnum(str, enum.Enum):
    coffee = "coffee"
    beer = "beer"
    coworking = "coworking"

class AvailabilityStatusEnum(str, enum.Enum):
    requested = "REQUESTED"
    matching = "MATCHING"
    matched = "MATCHED"
    meeting = "MEETING"
    attended = "ATTENDED"
    no_show = "NO_SHOW"
    revealed = "REVEALED"

class Availability(Base):
    __tablename__ = "availability"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    available_date = Column(Date, nullable=False)
    time_slot = Column(SAEnum(TimeSlotEnum), nullable=False)
    place_type = Column(SAEnum(PlaceTypeEnum), nullable=False)
    status = Column(SAEnum(AvailabilityStatusEnum), nullable=False)
