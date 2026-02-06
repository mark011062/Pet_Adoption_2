# app/routers/stats.py
from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db import get_db
from app import models

router = APIRouter(prefix="/stats", tags=["stats"])


@router.get("/", summary="Row counts and simple data-quality stats")
def get_stats(db: Session = Depends(get_db)):
    total_animals = db.query(func.count(models.Animal.id)).scalar() or 0
    total_shelters = db.query(func.count(models.Shelter.id)).scalar() or 0

    animals_missing_breed = (
        db.query(func.count(models.Animal.id))
        .filter(models.Animal.breed.is_(None))
        .scalar()
        or 0
    )
    animals_missing_outcome = (
        db.query(func.count(models.Animal.id))
        .filter(models.Animal.outcome_type.is_(None))
        .scalar()
        or 0
    )

    return {
        "row_counts": {
            "animals": total_animals,
            "shelters": total_shelters,
        },
        "data_quality": {
            "animals_missing_breed": animals_missing_breed,
            "animals_missing_outcome_type": animals_missing_outcome,
        },
    }
