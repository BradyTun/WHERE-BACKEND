
import uuid
from sqlalchemy import Column, String, Integer, ARRAY, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base
import enum

class CityEnum(str, enum.Enum):
    yangon = "Yangon"
    mandalay = "Mandalay"

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    anonymous_username = Column(String, nullable=False)
    display_name = Column(String, nullable=True)
    city = Column(SAEnum(CityEnum), nullable=True)
    interests = Column(ARRAY(String), nullable=True)
    preferred_group_size = Column(Integer, nullable=True)
