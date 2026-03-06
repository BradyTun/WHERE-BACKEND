from app.core.security import hash_password, verify_password, create_access_token, create_refresh_token, decode_token
from app.core.username_generator import generate_anonymous_username
from app.models.user import User
from app.models.auth_token import AuthToken
from app.schemas.auth import AuthSignup, AuthLogin, Token
from app.schemas.user import UserOut
from app.core.database import SessionLocal
from sqlalchemy.future import select
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from uuid import uuid4

security = HTTPBearer()

class AuthService:
    @staticmethod
    async def signup(data: AuthSignup):
        async with SessionLocal() as session:
            result = await session.execute(select(User).where(User.email == data.email))
            if result.scalar():
                raise HTTPException(status_code=400, detail="Email already registered")
            user = User(
                id=uuid4(), 
                email=data.email, 
                hashed_password=hash_password(data.password),
                anonymous_username=generate_anonymous_username()
            )
            session.add(user)
            await session.commit()
            await session.refresh(user)
            return UserOut(**user.__dict__)

    @staticmethod
    async def login(data: AuthLogin):
        async with SessionLocal() as session:
            result = await session.execute(select(User).where(User.email == data.email))
            user = result.scalar()
            if not user or not verify_password(data.password, user.hashed_password):
                raise HTTPException(status_code=401, detail="Invalid credentials")
            access_token = create_access_token({"sub": str(user.id)})
            refresh_token = create_refresh_token({"sub": str(user.id)})
            return Token(access_token=access_token, refresh_token=refresh_token)

    @staticmethod
    async def refresh(token: str):
        payload = decode_token(token)
        if not payload:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        access_token = create_access_token({"sub": payload["sub"]})
        refresh_token = create_refresh_token({"sub": payload["sub"]})
        return Token(access_token=access_token, refresh_token=refresh_token)

    @staticmethod
    async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
        token = credentials.credentials
        payload = decode_token(token)
        if not payload:
            raise HTTPException(status_code=401, detail="Invalid token")
        async with SessionLocal() as session:
            result = await session.execute(select(User).where(User.id == payload["sub"]))
            user = result.scalar()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
            return UserOut(**user.__dict__)
