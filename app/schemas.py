from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, time, datetime
from decimal import Decimal
from app.models import UserRole, BookingStatus, DayType, TimeType

#Models describe storage. Schemas describe communication.
# ─── User Schemas ────────────────────────────────────────

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    phone_number: Optional[str] = None
    role: Optional[UserRole] = UserRole.customer #importing the userrole

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    phone_number: Optional[str]
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Token Schemas ────────────────────────────────────────

class Token(BaseModel):
    access_token: str
    token_type: str
    

class TokenData(BaseModel):
    email: Optional[str] = None


# ─── Sport Schemas ────────────────────────────────────────

class SportCreate(BaseModel):
    name: str
    description: Optional[str] = None

class SportResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Facility Schemas ────────────────────────────────────────

class FacilityCreate(BaseModel):
    name: str
    sport_id: int
    capacity: int
    description: Optional[str] = None
    is_active: Optional[bool] = True

class FacilityResponse(BaseModel):
    id: int
    name: str
    sport_id: int
    capacity: int
    description: Optional[str]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Pricing Rule Schemas ────────────────────────────────────────

class PricingRuleCreate(BaseModel):
    sport_id: int
    day_type: DayType
    time_type: TimeType
    start_time: time
    end_time: time
    price_per_hour: Decimal

class PricingRuleResponse(BaseModel):
    id: int
    sport_id: int
    day_type: DayType
    time_type: TimeType
    start_time: time
    end_time: time
    price_per_hour: Decimal
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Booking Schemas ────────────────────────────────────────

class BookingCreate(BaseModel):
    facility_id: int
    booking_date: date
    start_time: time
    end_time: time
    number_of_players: int
    notes: Optional[str] = None

class BookingResponse(BaseModel):
    id: int
    user_id: int
    facility_id: int
    booking_date: date
    start_time: time
    end_time: time
    status: BookingStatus
    total_price: Optional[Decimal]
    number_of_players: int
    notes: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True #THIS LINE AUTOMATICALLY CONVERTS ORM -> JSON
        #THIS GIVE PERMISSION TO READ OBJECT PROPERTIES
