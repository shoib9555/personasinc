from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped, mapped_column
from .database import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    name: Mapped[str] = mapped_column(String)
    password_hash: Mapped[str] = mapped_column(String)

class Personality(Base):
    __tablename__ = "personalities"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    openness: Mapped[float] = mapped_column(Float)
    conscientiousness: Mapped[float] = mapped_column(Float)
    extraversion: Mapped[float] = mapped_column(Float)
    agreeableness: Mapped[float] = mapped_column(Float)
    neuroticism: Mapped[float] = mapped_column(Float)

class Skill(Base):
    __tablename__ = "skills"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    name: Mapped[str] = mapped_column(String)
    level: Mapped[int] = mapped_column(Integer)  # 1..5
    __table_args__ = (UniqueConstraint("user_id", "name", name="uq_user_skill"),)

class Availability(Base):
    __tablename__ = "availability"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    day: Mapped[str] = mapped_column(String)  # Mon..Sun
    slot: Mapped[str] = mapped_column(String) # Morn/Aft/Eve
    available: Mapped[int] = mapped_column(Integer)  # 0/1
    __table_args__ = (UniqueConstraint("user_id", "day", "slot", name="uq_user_day_slot"),)
