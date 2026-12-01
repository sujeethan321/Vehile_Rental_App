from sqlalchemy import Column, Integer, String, Enum, TIMESTAMP, func
from app.database import Base
import enum


# This enum defines the two user roles used by the rental system.
class RoleEnum(str, enum.Enum):
    customer = "customer"
    admin = "admin"


# This enum tracks whether an account can log in and use the system.
class AccountStatusEnum(str, enum.Enum):
    active = "active"
    inactive = "inactive"


# This table stores every registered user, including their login data and account role.
class User(Base):
    __tablename__ = "users"

    # This is the unique primary key for each user record.
    id = Column(Integer, primary_key=True, index=True)
    # This stores the user's full displayed name in the app.
    full_name = Column(String(100), nullable=False)
    # This keeps the email unique so each person has one account.
    email = Column(String(150), unique=True, nullable=False, index=True)
    # This holds the contact phone number when the user provides one.
    phone = Column(String(20))
    # This stores the hashed password, never the plain-text version.
    password_hash = Column(String(255), nullable=False)
    # This marks whether the user is a normal customer or admin.
    role = Column(Enum(RoleEnum), default=RoleEnum.customer)
    # This is used to temporarily disable a user without deleting their account.
    account_status = Column(Enum(AccountStatusEnum), default=AccountStatusEnum.active)
    # This timestamp records when the user record was created.
    created_at = Column(TIMESTAMP, server_default=func.now())
    # This timestamp automatically updates whenever the user profile changes.
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
