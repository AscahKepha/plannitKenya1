"""
services/event_service.py — Business logic for events.

Routes should stay thin. They call service functions instead of putting
all logic directly inside the endpoint.
"""

from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.data.demo_events import DEMO_EVENTS
from app.models.event import Event
from app.schemas.event import EventCreate


def list_events(session: Session) -> list[Event]:
    result = session.execute(select(Event).order_by(Event.date))
    return list(result.scalars().all())


def get_event(session: Session, event_id: str) -> Event | None:
    result = session.execute(select(Event).where(Event.id == event_id))
    return result.scalars().first()


def create_event(session: Session, payload: EventCreate) -> Event:
    event = Event(
        id=str(uuid4()),
        category=payload.category,
        title=payload.title,
        image=payload.image,
        description=payload.description,
        date=payload.date,
        county=payload.county,
    )
    session.add(event)
    session.commit()
    session.refresh(event)
    return event


def seed_demo_events(session: Session) -> None:
    """Insert demo events that are not already in the database."""
    for item in DEMO_EVENTS:
        existing = session.get(Event, item["id"])
        if existing is None:
            session.add(Event(**item))
    session.commit()
