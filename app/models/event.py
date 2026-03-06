import uuid
from sqlalchemy import Column, String, DateTime, Boolean
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

class Event(Base):
    __tablename__ = "events"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    scheduled_time = Column(DateTime, nullable=False)
    location_name = Column(String, nullable=False)
    reveal_status = Column(Boolean, default=False)
