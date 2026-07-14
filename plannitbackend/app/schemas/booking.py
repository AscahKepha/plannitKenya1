"""schemas/booking.py — Request/response shapes for bookings."""

from pydantic import BaseModel, Field


class AttendeeInput(BaseModel):
    id: str | None = None
    name: str = Field(min_length=1)
    email: str | None = None
    phone: str | None = None


class BookingInitiate(BaseModel):
    attendee: AttendeeInput
    event_id: str
    ticket_count: int = Field(default=1, ge=1)
    amount_cents: int = Field(default=0, ge=0)
    payment_method: str | None = None
    checkout_request_id: str | None = None


class BookingRead(BaseModel):
    booking_id: str
    status: str
