"""services/booking_service.py — Business logic for ticket bookings."""

from uuid import uuid4

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.attendee import Attendee
from app.models.booking import Booking
from app.schemas.booking import BookingInitiate
from app.services import event_service


def initiate_booking(session: Session, payload: BookingInitiate) -> Booking:
    event = event_service.get_event(session, payload.event_id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")

    attendee_id = payload.attendee.id or str(uuid4())
    attendee = Attendee(
        id=attendee_id,
        name=payload.attendee.name,
        email=payload.attendee.email,
        phone=payload.attendee.phone,
    )

    booking = Booking(
        id=str(uuid4()),
        attendee_id=attendee.id,
        event_id=payload.event_id,
        ticket_count=payload.ticket_count,
        amount_cents=payload.amount_cents,
        status="Pending",
        payment_method=payload.payment_method,
        checkout_request_id=payload.checkout_request_id,
    )

    session.merge(attendee)
    session.add(booking)
    session.commit()
    session.refresh(booking)
    return booking


def confirm_booking_by_checkout_id(
    session: Session,
    checkout_request_id: str,
    receipt_number: str | None = None,
) -> Booking | None:
    result = session.execute(
        select(Booking).where(Booking.checkout_request_id == checkout_request_id)
    )
    booking = result.scalars().first()
    if booking is None:
        return None

    booking.status = "Confirmed"
    if receipt_number:
        booking.receipt_number = receipt_number

    session.commit()
    session.refresh(booking)
    return booking
