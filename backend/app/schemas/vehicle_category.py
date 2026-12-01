from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


# This schema validates the admin input when creating a new vehicle category.
class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None


# This schema supports partial category edits without forcing the admin to resend every field.
class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


# This schema defines the category data returned to the frontend for display and filtering.
class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: Optional[str] = None
    created_at: datetime
