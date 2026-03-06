from app.models.availability import Availability
from app.schemas.availability import AvailabilityCreate, AvailabilityOut
from app.core.database import SessionLocal
from fastapi import HTTPException, Depends
from sqlalchemy.future import select
from uuid import uuid4

class AvailabilityService:
    @staticmethod
    async def create_availability(user_id, data: AvailabilityCreate):
        async with SessionLocal() as session:
            availability = Availability(id=uuid4(), user_id=user_id, **data.dict())
            session.add(availability)
            await session.commit()
            await session.refresh(availability)
            return AvailabilityOut(**availability.__dict__)

    @staticmethod
    async def get_user_availability(user_id):
        async with SessionLocal() as session:
            result = await session.execute(select(Availability).where(Availability.user_id == user_id))
            return [AvailabilityOut(**a.__dict__) for a in result.scalars().all()]

    @staticmethod
    async def delete_availability(user_id, id):
        async with SessionLocal() as session:
            result = await session.execute(select(Availability).where(Availability.id == id, Availability.user_id == user_id))
            availability = result.scalar()
            if not availability:
                raise HTTPException(status_code=404, detail="Availability not found")
            await session.delete(availability)
            await session.commit()
