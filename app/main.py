from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import Base, engine
from app.routes.auth import router as auth_router
from app.profiles.routes.profile import router as profile_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create all tables on startup
    Base.metadata.create_all(bind=engine)
    yield
    # No shutdown logic yet


app = FastAPI(
    title="Unified Wealth & Retirement AI Agent",
    lifespan=lifespan
)

# Phase 1 Auth
app.include_router(auth_router)

# Phase 2 Profile APIs
app.include_router(profile_router)


@app.get("/")
def health_check():
    return {"status": "OK"}

