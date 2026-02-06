# app/routers/animals.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.db import get_db

router = APIRouter(prefix="/animals", tags=["animals"])


@router.get("/", response_model=list[schemas.AnimalRead])
def list_animals(
    species: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(models.Animal)
    if species:
        query = query.filter(models.Animal.species == species)
    return query.limit(100).all()


@router.post("/", response_model=schemas.AnimalRead)
def create_animal(
    animal_in: schemas.AnimalCreate,
    db: Session = Depends(get_db),
):
    animal = models.Animal(**animal_in.dict())
    db.add(animal)
    db.commit()
    db.refresh(animal)
    return animal
