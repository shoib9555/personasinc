from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/skills", tags=["skills"])

@router.post("/{user_id}", response_model=schemas.SkillOut)
def add_skill(user_id: int, skill: schemas.SkillIn, db: Session = Depends(get_db)):
    s = models.Skill(user_id=user_id, name=skill.name, level=skill.level)
    db.add(s); db.commit(); db.refresh(s)
    return s

@router.get("/{user_id}", response_model=List[schemas.SkillOut])
def list_skills(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.Skill).filter(models.Skill.user_id == user_id).all()
