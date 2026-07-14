"""
api/routes/events.py — HTTP endpoints for events.

Each function here is a URL your frontend can call.
The route handler validates input, calls a service, and returns JSON.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_session
from app.core.config import settings
from app.schemas.event import EventCreate, EventRead
from app.services import event_service

router = APIRouter(prefix=f"/api/{settings.api_version}/events", tags=["events"])


@router.get("", response_model=list[EventRead])
def list_events(session: Session = Depends(get_session)) -> list[EventRead]:
    events = event_service.list_events(session)
    return [EventRead.model_validate(item) for item in events]


@router.get("/{event_id}", response_model=EventRead)
def get_event(event_id: str, session: Session = Depends(get_session)) -> EventRead:
    event = event_service.get_event(session, event_id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return EventRead.model_validate(event)


@router.post("", response_model=EventRead, status_code=201)
def create_event(
    payload: EventCreate,
    session: Session = Depends(get_session),
) -> EventRead:
    event = event_service.create_event(session, payload)
    return EventRead.model_validate(event)
