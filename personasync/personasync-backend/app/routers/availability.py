from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/availability", tags=["availability"])

@router.post("/{user_id}", response_model=schemas.AvailabilityOut)
def set_slot(user_id: int, slot: schemas.AvailabilityIn, db: Session = Depends(get_db)):
    a = models.Availability(user_id=user_id, day=slot.day, slot=slot.slot, available=slot.available)
    db.add(a); db.commit(); db.refresh(a)
    return a

@router.get("/{user_id}", response_model=List[schemas.AvailabilityOut])
def list_availability(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.Availability).filter(models.Availability.user_id == user_id).all()
