from pydantic import BaseModel, ConfigDict, field_validator
from typing import Optional
from datetime import date, datetime
from decimal import Decimal
from app.models.booking import BookingStatusEnum


# This schema validates the booking request and prevents customers from choosing dates in the past.
class BookingCreate(BaseModel):
    vehicle_id: int
    start_date: date
    end_date: date

    # This stops the user from creating a rental that begins before today.
    @field_validator("start_date")
    @classmethod
    def start_not_in_past(cls, v):
        if v < date.today():
            raise ValueError("start_date cannot be in the past")
        return v

    # This ensures the booking end date is not earlier than the start date.
    @field_validator("end_date")
    @classmethod
    def end_after_start(cls, v, info):
        start = info.data.get("start_date")
        if start and v < start:
            raise ValueError("end_date must be on or after start_date")
        return v


# This schema lets an admin update a booking's lifecycle status, such as confirmed or cancelled.
class BookingUpdate(BaseModel):
    booking_status: Optional[BookingStatusEnum] = None


# This schema defines the booking data returned to the client after the booking is created or updated.
class BookingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    vehicle_id: int
    start_date: date
    end_date: date
    rental_days: int
    price_per_day: Decimal
    total_amount: Decimal
    booking_status: BookingStatusEnum
    created_at: datetime
