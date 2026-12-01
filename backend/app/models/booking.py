from sqlalchemy import Column, Integer, Date, Numeric, Enum, TIMESTAMP, ForeignKey, func
from sqlalchemy.orm import relationship
from app.database import Base
import enum


# This enum tracks the lifecycle of a rental request from request to completion.
class BookingStatusEnum(str, enum.Enum):
    pending = "pending"
    confirmed = "confirmed"
    active = "active"
    completed = "completed"
    cancelled = "cancelled"


# This table stores every rental request made by a customer for a vehicle.
class Booking(Base):
    __tablename__ = "bookings"

    # This is the unique booking ID for each rental contract.
    id = Column(Integer, primary_key=True, index=True)
    # This links the booking to the customer who made it.
    customer_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    # This links the booking to the specific vehicle being rented.
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False, index=True)
    # This is the first day of the rental period.
    start_date = Column(Date, nullable=False)
    # This is the last day of the rental period.
    end_date = Column(Date, nullable=False)
    # This stores the total number of rental days for pricing and validation.
    rental_days = Column(Integer, nullable=False)
    # This records the price per day at the time the booking was created.
    price_per_day = Column(Numeric(10, 2), nullable=False)
    # This stores the final total amount the customer must pay.
    total_amount = Column(Numeric(10, 2), nullable=False)
    # This marks the booking state as pending, confirmed, active, completed, or cancelled.
    booking_status = Column(Enum(BookingStatusEnum), default=BookingStatusEnum.pending)
    # This is when the booking record was created.
    created_at = Column(TIMESTAMP, server_default=func.now())
    # This updates automatically when the booking changes.
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

    # This relationship gives access to the customer who owns the booking.
    customer = relationship("User")
    # This relationship gives access to the vehicle tied to the booking.
    vehicle = relationship("Vehicle", back_populates="bookings")
