from datetime import date
from pydantic import BaseModel, Field


class RawAnimalRow(BaseModel):
    animal_id: str
    name: str
    species: str
    breed: str
    sex: str
    age_years: float
    intake_date: date
    outcome_date: date | None = None
    outcome_type: str | None = None
    shelter_name: str
