from fastapi import APIRouter, Depends, HTTPException
from app.schemas.availability import AvailabilityCreate, AvailabilityOut
from app.services.availability_service import AvailabilityService
from app.services.auth_service import AuthService

router = APIRouter()

@router.post("/", response_model=AvailabilityOut)
async def create_availability(data: AvailabilityCreate, user=Depends(AuthService.get_current_user)):
    return await AvailabilityService.create_availability(user.id, data)

@router.get("/me", response_model=list[AvailabilityOut])
async def get_my_availability(user=Depends(AuthService.get_current_user)):
    return await AvailabilityService.get_user_availability(user.id)

@router.delete("/{id}")
async def delete_availability(id: str, user=Depends(AuthService.get_current_user)):
    await AvailabilityService.delete_availability(user.id, id)
    return {"detail": "Deleted"}
