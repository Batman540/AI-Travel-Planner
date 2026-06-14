from fastapi import FastAPI

from app.database.db import engine
from app.database.db import Base

from app.models.user import User

from app.routes.auth import router as auth_router
from app.routes.ai import router as ai_router
from app.models.trip import Trip


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(ai_router)


@app.get("/")
def root():
    return {
        "message": "AI Travel Planner Backend Running"
    }