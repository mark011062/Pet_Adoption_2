# run_etl.py
from app.db import SessionLocal
from etl.transform import validate_raw_csv
from etl.load import load_animals


def main():
    csv_path = "data/raw/animals.csv"
    rows = validate_raw_csv(csv_path)

    db = SessionLocal()
    try:
        load_animals(rows, db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
