from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List
from datetime import datetime, date, time
from decimal import Decimal
from app.database import get_db
from app import models, schemas
from app.auth import get_current_user

router = APIRouter(prefix="/bookings", tags=["Bookings"])


def calculate_price(sport_id: int, booking_date: date, start_time: time, end_time: time, db: Session) -> Decimal:
    """Calculate booking price based on pricing rules"""
    
    # Determine day type (weekday or weekend)
    # Monday = 0, Sunday = 6
    day_type = "weekend" if booking_date.weekday() >= 5 else "weekday"
    
    # Calculate duration in hours
    start_dt = datetime.combine(booking_date, start_time)
    end_dt = datetime.combine(booking_date, end_time)
    duration_hours = (end_dt - start_dt).total_seconds() / 3600
    
    # Find applicable pricing rule
    pricing_rule = db.query(models.PricingRule).filter(
        and_(
            models.PricingRule.sport_id == sport_id,
            models.PricingRule.day_type == day_type,
            models.PricingRule.start_time <= start_time,
            models.PricingRule.end_time >= end_time
        )
    ).first()
    
    if not pricing_rule:
        # Default price if no rule found
        return Decimal(40.00) * Decimal(duration_hours)
    
    total_price = pricing_rule.price_per_hour * Decimal(duration_hours)
    return total_price


def check_availability(facility_id: int, booking_date: date, start_time: time, end_time: time, db: Session, exclude_booking_id: int = None) -> bool:
    """Check if facility is available for the given time slot"""
    
    query = db.query(models.Booking).filter(
        and_(
            models.Booking.facility_id == facility_id,
            models.Booking.booking_date == booking_date,
            models.Booking.status != models.BookingStatus.cancelled,
            # Check for time overlap
            models.Booking.start_time < end_time,
            models.Booking.end_time > start_time
        )
    )
    
    # Exclude current booking when updating
    if exclude_booking_id:
        query = query.filter(models.Booking.id != exclude_booking_id)
    
    conflicting_booking = query.first()
    
    return conflicting_booking is None


# CREATE BOOKING
@router.post("/", response_model=schemas.BookingResponse, status_code=status.HTTP_201_CREATED)
def create_booking(
    booking: schemas.BookingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    # Validate facility exists
    facility = db.query(models.Facility).filter(models.Facility.id == booking.facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Facility not found"
        )
    
    # Check if facility is active
    if not facility.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Facility is not active"
        )
    
    # Validate end time is after start time
    if booking.end_time <= booking.start_time:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="End time must be after start time"
        )
    
    # Check availability (no conflicting bookings)
    if not check_availability(booking.facility_id, booking.booking_date, booking.start_time, booking.end_time, db):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This time slot is already booked"
        )
    
    # Calculate price
    total_price = calculate_price(
        facility.sport_id,
        booking.booking_date,
        booking.start_time,
        booking.end_time,
        db
    )
    
    # Create booking
    new_booking = models.Booking(
        user_id=current_user.id,
        facility_id=booking.facility_id,
        booking_date=booking.booking_date,
        start_time=booking.start_time,
        end_time=booking.end_time,
        number_of_players=booking.number_of_players,
        notes=booking.notes,
        total_price=total_price,
        status=models.BookingStatus.confirmed
    )
    
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    
    return new_booking


# GET ALL BOOKINGS
@router.get("/", response_model=List[schemas.BookingResponse])
def get_bookings(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role == models.UserRole.admin:
        # Admin sees all bookings
        bookings = db.query(models.Booking).all()
    else:
        # Regular users see only their bookings
        bookings = db.query(models.Booking).filter(models.Booking.user_id == current_user.id).all()
    
    return bookings


# GET ONE BOOKING
@router.get("/{booking_id}", response_model=schemas.BookingResponse)
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    
    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )
    
    # Check if user owns this booking (unless admin)
    if current_user.role != models.UserRole.admin and booking.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this booking"
        )
    
    return booking


# CANCEL BOOKING
@router.delete("/{booking_id}", status_code=status.HTTP_200_OK)
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    
    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )
    
    # Check if user owns this booking (unless admin)
    if current_user.role != models.UserRole.admin and booking.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to cancel this booking"
        )
    
    # Update status to cancelled
    booking.status = models.BookingStatus.cancelled
    db.commit()
    
    return {"message": "Booking cancelled successfully"}


# GET AVAILABLE SLOTS
@router.get("/availability/{facility_id}")
def get_available_slots(
    facility_id: int,
    booking_date: date,
    db: Session = Depends(get_db)
):
    # Validate facility exists
    facility = db.query(models.Facility).filter(models.Facility.id == facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Facility not found"
        )
    
    # Get all bookings for this facility on this date
    bookings = db.query(models.Booking).filter(
        and_(
            models.Booking.facility_id == facility_id,
            models.Booking.booking_date == booking_date,
            models.Booking.status != models.BookingStatus.cancelled
        )
    ).all()
    
    booked_slots = [
        {
            "start_time": str(b.start_time),
            "end_time": str(b.end_time)
        }
        for b in bookings
    ]
    
    return {
        "facility_id": facility_id,
        "facility_name": facility.name,
        "date": str(booking_date),
        "booked_slots": booked_slots
    }