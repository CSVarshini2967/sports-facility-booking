from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app import models, schemas
from app.auth import get_current_user, get_admin_user

router = APIRouter(prefix="/facilities", tags=["Facilities"])


# CREATE
@router.post("/", response_model=schemas.FacilityResponse, status_code=status.HTTP_201_CREATED)
def create_facility(
    facility: schemas.FacilityCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    # Check if sport exists
    sport = db.query(models.Sport).filter(models.Sport.id == facility.sport_id).first()
    if not sport:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sport not found"
        )
    
    new_facility = models.Facility(**facility.dict())
    db.add(new_facility)
    db.commit()
    db.refresh(new_facility)
    return new_facility


# READ ALL (with optional filter by sport)
@router.get("/", response_model=List[schemas.FacilityResponse])
def get_facilities(
    sport_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Facility)
    
    # Filter by sport if provided
    if sport_id:
        query = query.filter(models.Facility.sport_id == sport_id)
    
    facilities = query.all()
    return facilities


# READ ONE
@router.get("/{facility_id}", response_model=schemas.FacilityResponse)
def get_facility(facility_id: int, db: Session = Depends(get_db)):
    facility = db.query(models.Facility).filter(models.Facility.id == facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Facility not found"
        )
    return facility


# UPDATE
@router.put("/{facility_id}", response_model=schemas.FacilityResponse)
def update_facility(
    facility_id: int,
    facility_data: schemas.FacilityCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    facility = db.query(models.Facility).filter(models.Facility.id == facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Facility not found"
        )
    
    for key, value in facility_data.dict().items():
        setattr(facility, key, value)
    
    db.commit()
    db.refresh(facility)
    return facility


# DELETE
@router.delete("/{facility_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_facility(
    facility_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    facility = db.query(models.Facility).filter(models.Facility.id == facility_id).first()
    if not facility:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Facility not found"
        )
    
    db.delete(facility)
    db.commit()
    return None