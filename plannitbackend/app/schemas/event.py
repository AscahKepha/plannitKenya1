"""
schemas/event.py — Request and response shapes for the Events API.

Schemas validate incoming JSON and shape outgoing JSON.
They are separate from models because API data and database columns
are not always identical.
"""

from datetime import datetime

from pydantic import BaseModel, Field


class EventCreate(BaseModel):
    category: str = Field(min_length=1)
    title: str = Field(min_length=1)
    image: str = ""
    description: str = ""
    date: datetime
    county: str = Field(min_length=1)


class EventRead(BaseModel):
    id: str
    category: str
    title: str
    image: str
    description: str
    date: datetime
    county: str
    status: str

    model_config = {"from_attributes": True}
