# scripts/generate_sample_data.py
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

RAW_DIR = Path("data/raw")
ANIMALS_CSV = RAW_DIR / "animals.csv"
SHELTERS_CSV = RAW_DIR / "shelters.csv"


def ensure_dirs():
    RAW_DIR.mkdir(parents=True, exist_ok=True)


def get_shelters():
    shelters = [
        {"shelter_id": 1, "name": "Downtown Shelter", "city": "Louisville", "state": "KY"},
        {"shelter_id": 2, "name": "East Side Rescue", "city": "Louisville", "state": "KY"},
        {"shelter_id": 3, "name": "West Side Humane", "city": "Louisville", "state": "KY"},
        {"shelter_id": 4, "name": "Riverfront Animal Care", "city": "Jeffersonville", "state": "IN"},
    ]
    return shelters


def weighted_choice(options):
    breeds, weights = zip(*options)
    return random.choices(breeds, weights=weights, k=1)[0]


def get_dog_breed():
    dog_breed_weights = [
        ("American Pit Bull Terrier", 8),
        ("Pit Mix", 10),
        ("Labrador Mix", 6),
        ("Shepherd Mix", 6),
        ("Husky Mix", 4),
        ("Boxer", 3),
        ("German Shepherd", 5),
        ("Labrador Retriever", 4),
        ("Chihuahua", 3),
        ("Poodle", 2),
        ("Shih Tzu", 2),
        ("Yorkshire Terrier", 2),
        ("Cane Corso", 2),
        ("Corgi", 1),
        ("Akita", 1),
        ("Dalmatian", 1),
        ("Great Dane", 1),
        ("Mixed Breed", 12),
        ("Mutt", 10),
    ]
    return weighted_choice(dog_breed_weights)


def get_cat_breed():
    cat_breeds = [
        "Domestic Shorthair",
        "Domestic Mediumhair",
        "Domestic Longhair",
        "Siamese",
        "Tabby",
        "Tuxedo",
        "Calico",
        "Maine Coon",
        "Bengal",
        "Mixed",
    ]
    return random.choice(cat_breeds)


def get_other_species_and_breed():
    species = random.choice(["rabbit", "guinea pig", "ferret", "parrot", "other"])
    breeds = {
        "rabbit": ["Lop", "Rex", "Lionhead", "Mixed"],
        "guinea pig": ["American", "Abyssinian", "Peruvian", "Mixed"],
        "ferret": ["Standard", "Albino", "Sable", "Mixed"],
        "parrot": ["Budgie", "Cockatiel", "African Grey", "Macaw", "Mixed"],
        "other": ["Mixed", "Unknown"],
    }
    return species, random.choice(breeds.get(species, ["Mixed"]))


def generate_shelters_csv():
    shelters = get_shelters()
    with SHELTERS_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["shelter_id", "name", "city", "state"],
        )
        writer.writeheader()
        for s in shelters:
            writer.writerow(s)
    print(f"Wrote shelters to {SHELTERS_CSV.resolve()}")
    return shelters


def generate_animals_csv(n_rows: int = 2000):
    shelters = get_shelters()
    species_options = ["dog", "cat", "other"]
    sexes = ["M", "F", "Unknown"]
    outcome_types = ["adopted", "euthanized", "transferred", "returned", "none"]

    today = datetime(2024, 1, 1)

    with ANIMALS_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "animal_id",
                "name",
                "species",
                "breed",
                "sex",
                "age_years",
                "intake_date",
                "outcome_date",
                "outcome_type",
                "shelter_name",
            ],
        )
        writer.writeheader()

        for i in range(1, n_rows + 1):
            species = random.choice(species_options)

            if species == "dog":
                breed = get_dog_breed()
            elif species == "cat":
                breed = get_cat_breed()
            else:
                species, breed = get_other_species_and_breed()

            sex = random.choice(sexes)

            age_years = round(random.uniform(0.1, 15.0), 1)

            intake_offset_days = random.randint(0, 365)
            intake_date = today - timedelta(days=intake_offset_days)

            if random.random() < 0.8:
                outcome_offset_days = random.randint(0, 90)
                outcome_date = intake_date + timedelta(days=outcome_offset_days)
                outcome_type = random.choice(outcome_types[:-1])
                outcome_date_str = outcome_date.isoformat(timespec="seconds")
            else:
                outcome_date_str = ""
                outcome_type = ""

            shelter = random.choice(shelters)
            shelter_name = shelter["name"]

            if random.random() < 0.1:
                name = ""
            else:
                name = f"Animal_{i}"

            if random.random() < 0.15:
                breed_for_row = ""
            else:
                breed_for_row = breed

            if random.random() < 0.2:
                species_for_row = species.upper()
            else:
                species_for_row = species.lower()

            row = {
                "animal_id": f"A{i:05d}",
                "name": name,
                "species": species_for_row,
                "breed": breed_for_row,
                "sex": sex,
                "age_years": age_years,
                "intake_date": intake_date.isoformat(timespec="seconds"),
                "outcome_date": outcome_date_str,
                "outcome_type": outcome_type,
                "shelter_name": shelter_name,
            }

            writer.writerow(row)

    print(f"Wrote animals to {ANIMALS_CSV.resolve()}")


def main():
    ensure_dirs()
    generate_shelters_csv()
    generate_animals_csv(n_rows=200)


if __name__ == "__main__":
    main()
