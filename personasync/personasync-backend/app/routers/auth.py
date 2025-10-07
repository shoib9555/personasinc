from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db, Base, engine
from .. import models, schemas
from hashlib import sha256

router = APIRouter(prefix="/auth", tags=["auth"])

# Create tables on first import (simple dev convenience)
Base.metadata.create_all(bind=engine)

@router.post("/register", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if db.query(models.User).filter(models.User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    password_hash = sha256(user.password.encode()).hexdigest()
    u = models.User(email=user.email, name=user.name, password_hash=password_hash)
    db.add(u); db.commit(); db.refresh(u)
    return u
