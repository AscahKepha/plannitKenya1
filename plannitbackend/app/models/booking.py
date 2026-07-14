"""models/booking.py — Ticket bookings and payment status."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    attendee_id: Mapped[str] = mapped_column(String, ForeignKey("attendees.id"), nullable=False)
    event_id: Mapped[str] = mapped_column(String, ForeignKey("events.id"), nullable=False)
    ticket_count: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    amount_cents: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    currency: Mapped[str] = mapped_column(String(8), nullable=False, default="KES")
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="Pending")
    payment_method: Mapped[str] = mapped_column(String(32), nullable=True)
    checkout_request_id: Mapped[str] = mapped_column(String, nullable=True, index=True)
    receipt_number: Mapped[str] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    attendee = relationship("Attendee")
    event = relationship("Event")
