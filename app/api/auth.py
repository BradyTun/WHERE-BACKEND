from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.auth import AuthSignup, AuthLogin, Token
from app.services.auth_service import AuthService
from app.schemas.user import UserOut

router = APIRouter()

@router.post("/signup", response_model=UserOut)
async def signup(data: AuthSignup):
    return await AuthService.signup(data)

@router.post("/login", response_model=Token)
async def login(data: AuthLogin):
    return await AuthService.login(data)

@router.post("/refresh", response_model=Token)
async def refresh(token: str):
    return await AuthService.refresh(token)

@router.get("/me", response_model=UserOut)
async def me(user=Depends(AuthService.get_current_user)):
    return user
