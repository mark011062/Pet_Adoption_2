# tests/test_etl_validation.py
import pytest
from etl.schemas import RawAnimalRow


def test_valid_raw_animal_row():
    row = RawAnimalRow(
        animal_id="A123",
        name="Buddy",
        species="dog",
        breed="Mix",
        sex="M",
        age_years=2.5,
        intake_date="2024-01-01T10:00:00",
        outcome_date="2024-02-01T10:00:00",
        outcome_type="adopted",
        shelter_name="Downtown Shelter",
    )
    assert row.external_id == "A123"
    assert row.species == "dog"


def test_invalid_species_raises():
    with pytest.raises(ValueError):
        RawAnimalRow(
            animal_id="A124",
            name="Whiskers",
            species="iguana",
            breed="Lizard",
            sex="F",
            age_years=1.0,
            intake_date="2024-01-01T10:00:00",
            outcome_date=None,
            outcome_type=None,
            shelter_name="Downtown Shelter",
        )
