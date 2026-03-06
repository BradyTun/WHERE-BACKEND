from app.models.event import Event
from app.models.event_participant import EventParticipant
from app.schemas.event import EventOut, EventStatusUpdate
from app.core.database import SessionLocal
from fastapi import HTTPException, Depends
from sqlalchemy.future import select
from uuid import uuid4

class EventService:
    @staticmethod
    async def get_user_events(user_id):
        async with SessionLocal() as session:
            result = await session.execute(select(EventParticipant).where(EventParticipant.user_id == user_id))
            event_ids = [ep.event_id for ep in result.scalars().all()]
            events = []
            for eid in event_ids:
                event_result = await session.execute(select(Event).where(Event.id == eid))
                event = event_result.scalar()
                if event:
                    events.append(EventOut(
                        id=event.id,
                        scheduled_time=str(event.scheduled_time),
                        location_name=event.location_name,
                        reveal_status=event.reveal_status,
                        participant_aliases=[]
                    ))
            return events

    @staticmethod
    async def get_event(user_id, id):
        async with SessionLocal() as session:
            event_result = await session.execute(select(Event).where(Event.id == id))
            event = event_result.scalar()
            if not event:
                raise HTTPException(status_code=404, detail="Event not found")
            return EventOut(
                id=event.id,
                scheduled_time=str(event.scheduled_time),
                location_name=event.location_name,
                reveal_status=event.reveal_status,
                participant_aliases=[]
            )

    @staticmethod
    async def update_event_status(user_id, id, status):
        async with SessionLocal() as session:
            participant_result = await session.execute(select(EventParticipant).where(EventParticipant.event_id == id, EventParticipant.user_id == user_id))
            participant = participant_result.scalar()
            if not participant:
                raise HTTPException(status_code=404, detail="Participant not found")
            participant.attended = status == "attended"
            await session.commit()

    @staticmethod
    async def run_matching():
        # MVP: stub for matching logic
        pass
