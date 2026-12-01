from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import models
from app.routers import auth, vehicle_category, vehicle, booking, dashboard
from app.routers import user

# This creates the main FastAPI application that exposes the vehicle rental backend to the frontend.
app = FastAPI(title="Vehicle Rental Management API")

# This registers the user management routes so customer and admin profiles can be managed through the API.
app.include_router(user.router)

# This loads the admin statistics routes used by the dashboard page.
app.include_router(dashboard.router)

# This allows the React frontend running on localhost:5173 to call the backend without CORS issues.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# These routers expose the authentication, vehicle category, vehicle, and booking APIs.
app.include_router(auth.router)
app.include_router(vehicle_category.router)
app.include_router(vehicle.router)
app.include_router(booking.router)


# This root endpoint confirms the API is running and reachable from the browser or frontend.
@app.get("/")
def root():
    return {"message": "Vehicle Rental API is running"}
