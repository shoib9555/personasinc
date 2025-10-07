from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/personality", tags=["personality"])

@router.post("/{user_id}", response_model=schemas.PersonalityOut)
def save_personality(user_id: int, data: schemas.PersonalityIn, db: Session = Depends(get_db)):
    p = models.Personality(user_id=user_id, **data.model_dump())
    db.add(p); db.commit(); db.refresh(p)
    return p
