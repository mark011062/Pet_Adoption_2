# etl/schemas.py
from datetime import datetime
from pydantic import BaseModel, Field, validator


class RawAnimalRow(BaseModel):
    external_id: str = Field(..., alias="animal_id")
    name: str | None = None
    species: str
    breed: str | None = None
    sex: str | None = None
    age_years: float | None = None
    intake_date: str | None = None
    outcome_date: str | None = None
    outcome_type: str | None = None
    shelter_name: str | None = None

    @validator("species")
    def species_must_be_known(cls, v: str) -> str:
        allowed = {"dog", "cat", "other"}
        if v.lower() not in allowed:
            raise ValueError(f"species '{v}' not in {allowed}")
        return v.lower()

    @validator("age_years")
    def age_non_negative(cls, v):
        if v is None:
            return v
        if v < 0:
            raise ValueError("age_years cannot be negative")
        return v

    @validator("intake_date", "outcome_date")
    def date_format(cls, v):
        if v is None or v == "":
            return None
        try:
            return datetime.fromisoformat(v)
        except ValueError:
            raise ValueError(f"Invalid date format: {v}")
