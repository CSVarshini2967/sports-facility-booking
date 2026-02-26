from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas
from app.auth import get_current_user, get_admin_user

router = APIRouter(prefix="/sports", tags=["Sports"])


# CREATE - Add a new sport (admin only)
@router.post("/", response_model=schemas.SportResponse, status_code=status.HTTP_201_CREATED)
def create_sport(
    sport: schemas.SportCreate, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)  # Only admins can create
):
    # Check if sport already exists
    existing = db.query(models.Sport).filter(models.Sport.name == sport.name).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sport already exists"
        )
    
    # Create new sport
    new_sport = models.Sport(**sport.dict())
    db.add(new_sport)
    db.commit()
    db.refresh(new_sport)
    return new_sport


# READ ALL - Get all sports (anyone can view)
@router.get("/", response_model=List[schemas.SportResponse])
def get_sports(db: Session = Depends(get_db)):
    sports = db.query(models.Sport).all()
    return sports


# READ ONE - Get sport by ID (anyone can view)
@router.get("/{sport_id}", response_model=schemas.SportResponse)
def get_sport(sport_id: int, db: Session = Depends(get_db)):
    sport = db.query(models.Sport).filter(models.Sport.id == sport_id).first()
    if not sport:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sport not found"
        )
    return sport


# UPDATE - Update a sport (admin only)
@router.put("/{sport_id}", response_model=schemas.SportResponse)
def update_sport(
    sport_id: int,
    sport_data: schemas.SportCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    sport = db.query(models.Sport).filter(models.Sport.id == sport_id).first()
    if not sport:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sport not found"
        )
    
    # Update fields
    for key, value in sport_data.dict().items():
        setattr(sport, key, value)
    
    db.commit()
    db.refresh(sport)
    return sport


# DELETE - Delete a sport (admin only)
@router.delete("/{sport_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sport(
    sport_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    sport = db.query(models.Sport).filter(models.Sport.id == sport_id).first()
    if not sport:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sport not found"
        )
    
    db.delete(sport)
    db.commit()
    return None