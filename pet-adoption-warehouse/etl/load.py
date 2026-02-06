# etl/load.py
from sqlalchemy.orm import Session

from app import models
from etl.schemas import RawAnimalRow


def load_animals(rows: list[RawAnimalRow], db: Session):
    shelter_cache: dict[str, models.Shelter] = {}

    for r in rows:
        shelter_obj = None

        if r.shelter_name:
            # cache lookup first
            shelter_obj = shelter_cache.get(r.shelter_name)

            if shelter_obj is None:
                shelter_obj = (
                    db.query(models.Shelter)
                    .filter(models.Shelter.name == r.shelter_name)
                    .first()
                )

                if shelter_obj is None:
                    # If your Shelter model/table requires city/state (NOT NULL),
                    # give safe defaults so inserts don't rollback.
                    shelter_obj = models.Shelter(
                        name=r.shelter_name,
                        city="Unknown",
                        state="NA",
                    )
                    db.add(shelter_obj)
                    db.flush()  # assigns shelter_obj.id

                shelter_cache[r.shelter_name] = shelter_obj

        age_months = None
        if r.age_years is not None:
            age_months = int(float(r.age_years) * 12)

        animal = models.Animal(
            # RawAnimalRow has animal_id, not external_id
            external_id=r.animal_id,
            name=r.name,
            species=r.species,
            breed=r.breed,
            sex=r.sex,
            age_months=age_months,
            shelter_id=shelter_obj.id if shelter_obj else None,
            intake_date=r.intake_date,
            outcome_date=r.outcome_date,
            outcome_type=r.outcome_type,
        )

        db.add(animal)

    db.commit()
