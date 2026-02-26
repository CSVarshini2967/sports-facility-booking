from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Date, Numeric, Enum, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

# Python enums for database enum types
class UserRole(str, enum.Enum):#enum is used to define a fixed set if numbers
    customer = "customer"
    admin = "admin"

class BookingStatus(str, enum.Enum): 
    pending = "pending"
    confirmed = "confirmed"
    cancelled = "cancelled"
    completed = "completed"

class DayType(str, enum.Enum):
    weekday = "weekday"
    weekend = "weekend"

class TimeType(str, enum.Enum):
    peak = "peak"
    off_peak = "off_peak"


# User Model
class User(Base):
    __tablename__ = "users" #SETS THE ACTUAL TABLE NAME

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    phone_number = Column(String)
    role = Column(Enum(UserRole), default=UserRole.customer) #RESTRICTS TO PREDEFINED VALUES
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    bookings = relationship("Booking", back_populates="user")


# Sport Model
class Sport(Base):
    __tablename__ = "sports"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    facilities = relationship("Facility", back_populates="sport")
    pricing_rules = relationship("PricingRule", back_populates="sport")


# Facility Model
class Facility(Base):
    __tablename__ = "facilities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    sport_id = Column(Integer, ForeignKey("sports.id"), nullable=False)
    capacity = Column(Integer, nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    sport = relationship("Sport", back_populates="facilities")
    bookings = relationship("Booking", back_populates="facility")


# Booking Model
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    facility_id = Column(Integer, ForeignKey("facilities.id"), nullable=False)
    booking_date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.pending)
    total_price = Column(Numeric(10, 2))
    number_of_players = Column(Integer, nullable=False)
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="bookings")
    facility = relationship("Facility", back_populates="bookings")


# Pricing Rule Model
class PricingRule(Base):
    __tablename__ = "pricing_rules"

    id = Column(Integer, primary_key=True, index=True)
    sport_id = Column(Integer, ForeignKey("sports.id"), nullable=False)
    day_type = Column(Enum(DayType), nullable=False)
    time_type = Column(Enum(TimeType), nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    price_per_hour = Column(Numeric(10, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    sport = relationship("Sport", back_populates="pricing_rules")