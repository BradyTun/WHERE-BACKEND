from app.models.user import User
from app.schemas.user import UserOut, UserUpdate
from app.core.database import SessionLocal
from fastapi import HTTPException, Depends
from sqlalchemy.future import select

class UserService:
    @staticmethod
    async def update_user(user_id, data: UserUpdate):
        async with SessionLocal() as session:
            result = await session.execute(select(User).where(User.id == user_id))
            user = result.scalar()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
            for field, value in data.dict(exclude_unset=True).items():
                setattr(user, field, value)
            await session.commit()
            await session.refresh(user)
            return UserOut(**user.__dict__)
