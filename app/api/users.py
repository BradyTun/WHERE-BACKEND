from fastapi import APIRouter, Depends, HTTPException
from app.schemas.user import UserOut, UserUpdate
from app.services.user_service import UserService
from app.services.auth_service import AuthService

router = APIRouter()

@router.get("/me", response_model=UserOut)
async def get_me(user=Depends(AuthService.get_current_user)):
    return user

@router.patch("/me", response_model=UserOut)
async def update_me(data: UserUpdate, user=Depends(AuthService.get_current_user)):
    return await UserService.update_user(user.id, data)
