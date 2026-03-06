from fastapi import APIRouter, Depends, HTTPException
from app.schemas.event import EventOut, EventStatusUpdate
from app.services.event_service import EventService
from app.services.auth_service import AuthService

router = APIRouter()

@router.get("/me", response_model=list[EventOut])
async def get_my_events(user=Depends(AuthService.get_current_user)):
    return await EventService.get_user_events(user.id)

@router.get("/{id}", response_model=EventOut)
async def get_event(id: str, user=Depends(AuthService.get_current_user)):
    return await EventService.get_event(user.id, id)

@router.post("/{id}/status")
async def update_event_status(id: str, data: EventStatusUpdate, user=Depends(AuthService.get_current_user)):
    await EventService.update_event_status(user.id, id, data.status)
    return {"detail": "Status updated"}

@router.post("/internal/run-matching")
async def run_matching():
    await EventService.run_matching()
    return {"detail": "Matching triggered"}
