from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from typing import Optional
from app.models.user import RoleEnum, AccountStatusEnum


# This schema validates the data needed to create a new user account.
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    password: str


# This schema validates the login request that the frontend sends to issue a JWT token.
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# This schema allows the user to change only the fields they are allowed to update in their profile.
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None


# This schema controls what user details are returned to the client without exposing sensitive fields like password hash.
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    role: RoleEnum
    account_status: AccountStatusEnum
    created_at: datetime


# This schema defines the JWT response returned after a successful login.
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# This schema lets an admin change a customer's account status without exposing other private data.
class UserStatusUpdate(BaseModel):
    account_status: AccountStatusEnum
