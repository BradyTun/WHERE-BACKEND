import uvicorn
from fastapi import FastAPI
from app.core.config import settings
from app.core.database import init_db
from fastapi.middleware.cors import CORSMiddleware
from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.availability import router as availability_router
from app.api.events import router as events_router
from app.api.friends import router as friends_router

app = FastAPI(title="Random Tech Networking Platform", version="1.0.0")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, prefix="/users", tags=["users"])
app.include_router(availability_router, prefix="/availability", tags=["availability"])
app.include_router(events_router, prefix="/events", tags=["events"])
app.include_router(friends_router, prefix="/friends", tags=["friends"])

@app.on_event("startup")
async def on_startup():
    await init_db()

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=int(settings.PORT))
