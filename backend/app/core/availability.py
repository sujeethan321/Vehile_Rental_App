from sqlalchemy.orm import Session
from datetime import date
from typing import Optional
from app.models.booking import Booking, BookingStatusEnum

# These booking states prevent a vehicle from being double-booked on overlapping dates.
BLOCKING_STATUSES = [
    BookingStatusEnum.pending,
    BookingStatusEnum.confirmed,
    BookingStatusEnum.active,
]


# This function checks whether a vehicle is free for the selected rental period before creating or confirming a booking.
def is_vehicle_available(
    db: Session,
    vehicle_id: int,
    start_date: date,
    end_date: date,
    exclude_booking_id: Optional[int] = None,
) -> bool:
    """
    Returns True if the vehicle has NO conflicting booking in the given range.
    Overlap rule: existing.start_date <= new.end_date AND existing.end_date >= new.start_date
    """
    query = db.query(Booking).filter(
        Booking.vehicle_id == vehicle_id,
        Booking.booking_status.in_(BLOCKING_STATUSES),
        Booking.start_date <= end_date,
        Booking.end_date >= start_date,
    )

    # This allows the booking being edited to skip itself during the conflict check.
    if exclude_booking_id is not None:
        query = query.filter(Booking.id != exclude_booking_id)

    conflicting = query.first()
    return conflicting is None
