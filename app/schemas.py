# app/schemas.py
from datetime import datetime
from pydantic import BaseModel


class ShelterBase(BaseModel):
    name: str
    city: str | None = None
    state: str | None = None


class ShelterCreate(ShelterBase):
    pass


class ShelterRead(ShelterBase):
    id: int

    class Config:
        from_attributes = True


class AnimalBase(BaseModel):
    external_id: str
    name: str | None = None
    species: str
    breed: str | None = None
    sex: str | None = None
    age_months: int | None = None
    shelter_id: int | None = None
    intake_date: datetime | None = None
    outcome_date: datetime | None = None
    outcome_type: str | None = None


class AnimalCreate(AnimalBase):
    pass


class AnimalRead(AnimalBase):
    id: int

    class Config:
        from_attributes = True
