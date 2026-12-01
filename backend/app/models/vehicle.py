from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    Enum,
    TIMESTAMP,
    ForeignKey,
    func,
)
from sqlalchemy.orm import relationship
from app.database import Base
import enum


# This enum shows whether the vehicle uses a manual or automatic transmission.
class TransmissionEnum(str, enum.Enum):
    manual = "manual"
    automatic = "automatic"


# This enum lists the supported fuel types for a rental car.
class FuelTypeEnum(str, enum.Enum):
    petrol = "petrol"
    diesel = "diesel"
    hybrid = "hybrid"
    electric = "electric"


# This tells whether the car is currently available, rented, under maintenance, or disabled.
class AvailabilityStatusEnum(str, enum.Enum):
    available = "available"
    rented = "rented"
    maintenance = "maintenance"
    inactive = "inactive"


# This indicates whether a vehicle record is active in the system or archived/inactive.
class VehicleStatusEnum(str, enum.Enum):
    active = "active"
    inactive = "inactive"


# This table groups vehicles into categories such as SUV, sedan, or premium vehicles.
class VehicleCategory(Base):
    __tablename__ = "vehicle_categories"

    # This is the category ID used to organize multiple vehicles.
    id = Column(Integer, primary_key=True, index=True)
    # This is the category name shown in the UI and used for filtering.
    name = Column(String(50), unique=True, nullable=False)
    # This adds a short description of the category for admin understanding.
    description = Column(String(255))
    # This stores when the category was created.
    created_at = Column(TIMESTAMP, server_default=func.now())

    # This relationship links each category to the vehicles assigned to it.
    vehicles = relationship("Vehicle", back_populates="category")


# This table stores all rental vehicles and their booking-related details.
class Vehicle(Base):
    __tablename__ = "vehicles"

    # This is the vehicle's unique database ID.
    id = Column(Integer, primary_key=True, index=True)
    # This is the public name shown to customers, like "City Car Deluxe".
    name = Column(String(100), nullable=False)
    # This stores the brand name for searching and filtering.
    brand = Column(String(100), nullable=False, index=True)
    # This stores the model name such as Corolla or C-Class.
    model = Column(String(100), nullable=False)
    # This stores the manufacturing year so the user sees the vehicle age.
    manufacturing_year = Column(Integer, nullable=False)
    # This unique registration number prevents duplicate vehicle records.
    registration_number = Column(String(50), unique=True, nullable=False)
    # This links the vehicle to its category for grouping and filtering.
    category_id = Column(Integer, ForeignKey("vehicle_categories.id"))
    # This describes whether the car is manual or automatic.
    transmission = Column(Enum(TransmissionEnum), nullable=False)
    # This stores the fuel type used by the vehicle.
    fuel_type = Column(Enum(FuelTypeEnum), nullable=False)
    # This records the number of seats available in the car.
    seats = Column(Integer, nullable=False)
    # This is the daily rental price that is used for booking cost calculation.
    price_per_day = Column(Numeric(10, 2), nullable=False)
    # This stores an image link so the frontend can display the vehicle photo.
    image_url = Column(String(500))
    # This keeps the current mileage for transparency and maintenance tracking.
    mileage = Column(Numeric(10, 2))
    # This stores vehicle color for identification in the UI.
    color = Column(String(50))
    # This status tells whether the vehicle is free, rented, or unavailable for maintenance.
    availability_status = Column(
        Enum(AvailabilityStatusEnum),
        default=AvailabilityStatusEnum.available,
        index=True,
    )
    # This indicates whether the vehicle is generally active in the system.
    vehicle_status = Column(Enum(VehicleStatusEnum), default=VehicleStatusEnum.active)
    # This tracks when the record was first stored.
    created_at = Column(TIMESTAMP, server_default=func.now())
    # This refreshes automatically when the vehicle is changed later.
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

    # This relationship links each vehicle back to its category.
    category = relationship("VehicleCategory", back_populates="vehicles")
    # This relationship lets the system fetch all bookings associated with this vehicle.
    bookings = relationship("Booking", back_populates="vehicle")
