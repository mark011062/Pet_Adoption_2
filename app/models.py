# app/models.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from .db import Base


class Shelter(Base):
    __tablename__ = "shelters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    city = Column(String, nullable=True)
    state = Column(String, nullable=True)

    animals = relationship("Animal", back_populates="shelter")


class Animal(Base):
    __tablename__ = "animals"

    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String, index=True, nullable=False)
    name = Column(String, nullable=True)
    species = Column(String, nullable=False)
    breed = Column(String, nullable=True)
    sex = Column(String, nullable=True)
    age_months = Column(Integer, nullable=True)

    shelter_id = Column(Integer, ForeignKey("shelters.id"))
    intake_date = Column(DateTime, nullable=True)
    outcome_date = Column(DateTime, nullable=True)
    outcome_type = Column(String, nullable=True)

    shelter = relationship("Shelter", back_populates="animals")
