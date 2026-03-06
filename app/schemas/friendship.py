from pydantic import BaseModel
from uuid import UUID

class FriendshipCreate(BaseModel):
    user_id: UUID

class FriendshipOut(BaseModel):
    id: UUID
    user_id: UUID
    friend_id: UUID
