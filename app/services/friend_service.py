from app.models.friendship import Friendship
from app.schemas.friendship import FriendshipOut
from app.core.database import SessionLocal
from fastapi import HTTPException, Depends
from sqlalchemy.future import select
from uuid import uuid4

class FriendService:
    @staticmethod
    async def add_friend(user_id, friend_id):
        async with SessionLocal() as session:
            friendship = Friendship(id=uuid4(), user_id=user_id, friend_id=friend_id)
            session.add(friendship)
            await session.commit()
            await session.refresh(friendship)
            return FriendshipOut(**friendship.__dict__)

    @staticmethod
    async def get_friends(user_id):
        async with SessionLocal() as session:
            result = await session.execute(select(Friendship).where(Friendship.user_id == user_id))
            return [FriendshipOut(**f.__dict__) for f in result.scalars().all()]
