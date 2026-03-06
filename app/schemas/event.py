from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID

class EventOut(BaseModel):
    id: UUID
    scheduled_time: str
    location_name: str
    reveal_status: bool
    participant_aliases: List[str]

class EventStatusUpdate(BaseModel):
    status: str
