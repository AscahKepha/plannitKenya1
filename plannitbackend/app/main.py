"""
main.py — Application entry point.

This file:
1. Creates the FastAPI app
2. Registers all route modules
3. Creates database tables on startup
4. Seeds demo events when the DB is empty
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.bookings import router as bookings_router
from app.api.routes.events import router as events_router
from app.api.routes.health import router as health_router
from app.core.config import settings
from app.core.database import SessionLocal, init_db
from app.services.event_service import seed_demo_events


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    with SessionLocal() as session:
        seed_demo_events(session)
    yield


app = FastAPI(title=settings.app_title, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5173",
        "http://localhost:5173",
        "http://127.0.0.1:5174",
        "http://localhost:5174",
        "http://127.0.0.1:5175",
        "http://localhost:5175",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(events_router)
app.include_router(bookings_router)
