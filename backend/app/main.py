from fastapi import FastAPI
from app.routers import cost
from app.database import setup_database
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await setup_database()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/health")
async def get_health():
    return {"ok": True}

app.include_router(cost.router)
