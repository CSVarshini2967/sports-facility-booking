from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app import models, schemas
from app.auth import get_current_user, get_admin_user

router = APIRouter(prefix="/pricing-rules", tags=["Pricing Rules"])


# CREATE
@router.post("/", response_model=schemas.PricingRuleResponse, status_code=status.HTTP_201_CREATED)
def create_pricing_rule(
    rule: schemas.PricingRuleCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    # Check if sport exists
    sport = db.query(models.Sport).filter(models.Sport.id == rule.sport_id).first()
    if not sport:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sport not found"
        )
    
    new_rule = models.PricingRule(**rule.dict())
    db.add(new_rule)
    db.commit()
    db.refresh(new_rule)
    return new_rule


# READ ALL (with optional filter by sport)
@router.get("/", response_model=List[schemas.PricingRuleResponse])
def get_pricing_rules(
    sport_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.PricingRule)
    
    if sport_id:
        query = query.filter(models.PricingRule.sport_id == sport_id)
    
    rules = query.all()
    return rules


# READ ONE
@router.get("/{rule_id}", response_model=schemas.PricingRuleResponse)
def get_pricing_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.query(models.PricingRule).filter(models.PricingRule.id == rule_id).first()
    if not rule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pricing rule not found"
        )
    return rule


# UPDATE
@router.put("/{rule_id}", response_model=schemas.PricingRuleResponse)
def update_pricing_rule(
    rule_id: int,
    rule_data: schemas.PricingRuleCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    rule = db.query(models.PricingRule).filter(models.PricingRule.id == rule_id).first()
    if not rule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pricing rule not found"
        )
    
    for key, value in rule_data.dict().items():
        setattr(rule, key, value)
    
    db.commit()
    db.refresh(rule)
    return rule


# DELETE
@router.delete("/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pricing_rule(
    rule_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_admin_user)
):
    rule = db.query(models.PricingRule).filter(models.PricingRule.id == rule_id).first()
    if not rule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pricing rule not found"
        )
    
    db.delete(rule)
    db.commit()
    return None