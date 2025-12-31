from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import Base, engine
from app.routes.auth import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="Unified Wealth & Retirement AI Agent",
    lifespan=lifespan
)

app.include_router(auth_router)

@app.get("/")
def health_check():
    return {"status": "OK"}
