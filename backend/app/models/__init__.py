# This file imports the main model classes so SQLAlchemy can register them together when the app starts.
from app.models.user import User
from app.models.vehicle import Vehicle, VehicleCategory
from app.models.booking import Booking
