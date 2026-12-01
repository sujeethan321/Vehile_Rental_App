from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.core.deps import require_admin
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse, UserStatusUpdate

# This router manages customer records and allows admins to search, view, and change account status.
router = APIRouter(prefix="/users", tags=["Users"])


# This endpoint lists all customer accounts and supports search by name or email.
@router.get("/", response_model=List[UserResponse])
def list_customers(
    search: Optional[str] = Query(None, description="Search by name or email"),
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    query = db.query(User).filter(User.role == "customer")

    if search:
        like = f"%{search}%"
        query = query.filter(or_(User.full_name.ilike(like), User.email.ilike(like)))

    return query.order_by(User.id).all()


# This endpoint fetches one customer record for admin review or updates.
@router.get("/{user_id}", response_model=UserResponse)
def get_customer(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# This endpoint lets admins activate or deactivate a customer account while preventing admin account changes.
@router.put("/{user_id}/status", response_model=UserResponse)
def update_customer_status(
    user_id: int,
    payload: UserStatusUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.role == "admin":
        raise HTTPException(
            status_code=400, detail="Cannot change status of an admin account"
        )

    user.account_status = payload.account_status
    db.commit()
    db.refresh(user)
    return user
