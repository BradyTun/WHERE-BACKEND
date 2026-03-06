from fastapi import APIRouter, Depends
from app.schemas.friendship import FriendshipCreate, FriendshipOut
from app.services.friend_service import FriendService
from app.services.auth_service import AuthService

router = APIRouter()

@router.post("/{user_id}", response_model=FriendshipOut)
async def add_friend(user_id: str, user=Depends(AuthService.get_current_user)):
    return await FriendService.add_friend(user.id, user_id)

@router.get("/", response_model=list[FriendshipOut])
async def get_friends(user=Depends(AuthService.get_current_user)):
    return await FriendService.get_friends(user.id)
