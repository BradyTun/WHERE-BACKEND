import asyncio
from app.core.database import SessionLocal
from app.models.availability import Availability
from app.models.event import Event
from app.models.event_participant import EventParticipant
from sqlalchemy.future import select

async def check():
    async with SessionLocal() as session:
        # Check availabilities
        result = await session.execute(select(Availability))
        avails = result.scalars().all()
        print(f'\nFound {len(avails)} availability records:')
        for a in avails:
            print(f'  - ID: {a.id}, Date: {a.available_date}, Time: {a.time_slot}, Status: {a.status}')
        
        # Check events
        result = await session.execute(select(Event))
        events = result.scalars().all()
        print(f'\nFound {len(events)} event records:')
        for e in events:
            print(f'  - ID: {e.id}, Time: {e.scheduled_time}')
        
        # Check event participants
        result = await session.execute(select(EventParticipant))
        participants = result.scalars().all()
        print(f'\nFound {len(participants)} event participant records:')
        for p in participants:
            print(f'  - Event ID: {p.event_id}, User ID: {p.user_id}')

asyncio.run(check())
