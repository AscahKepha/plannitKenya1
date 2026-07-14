"""api/routes/bookings.py — Endpoints for starting and confirming bookings."""

from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.api.deps import get_session
from app.core.config import settings
from app.schemas.booking import BookingInitiate, BookingRead
from app.services import booking_service

router = APIRouter(prefix=f"/api/{settings.api_version}/bookings", tags=["bookings"])


@router.post("/initiate", response_model=BookingRead, status_code=201)
def initiate_booking(
    payload: BookingInitiate,
    session: Session = Depends(get_session),
) -> BookingRead:
    booking = booking_service.initiate_booking(session, payload)
    return BookingRead(booking_id=booking.id, status=booking.status.lower())


@router.post("/mpesa-callback")
async def mpesa_callback(
    request: Request,
    session: Session = Depends(get_session),
) -> dict[str, Any]:
    """
    Safaricom calls this URL after an M-Pesa STK push.
    For now we mark the booking as confirmed when ResultCode is 0.
    """
    payload = await request.json()

    checkout_id = None
    result_code = None
    receipt_number = None

    body = payload.get("Body") if isinstance(payload, dict) else None
    if isinstance(body, dict):
        stk = body.get("stkCallback") or body.get("STKCallback")
        if isinstance(stk, dict):
            checkout_id = stk.get("CheckoutRequestID") or stk.get("checkoutRequestID")
            result_code = stk.get("ResultCode")
            metadata = stk.get("CallbackMetadata") or {}
            items = metadata.get("Item") or []
            for item in items:
                if item.get("Name") == "MpesaReceiptNumber":
                    receipt_number = item.get("Value")

    checkout_id = checkout_id or payload.get("CheckoutRequestID")
    result_code = result_code if result_code is not None else payload.get("ResultCode")

    if not checkout_id:
        return {"status": "ignored", "reason": "missing checkout id"}

    if result_code != 0:
        return {"status": "failed", "checkout_request_id": checkout_id}

    booking = booking_service.confirm_booking_by_checkout_id(
        session,
        str(checkout_id),
        receipt_number=receipt_number,
    )
    if booking is None:
        raise HTTPException(status_code=404, detail="No matching booking found")

    return {"status": "ok", "booking_id": booking.id}
