# etl/transform.py
import csv
import math
from typing import Any, Dict, List

from .models import RawAnimalRow


def _clean_cell(v: Any) -> Any:
    """
    Normalize raw CSV cell values.

    Rules:
    - Convert float NaN (common if data came through pandas) -> None
    - Strip strings
    - Convert empty strings / "nan" / "none" -> None
    """
    if v is None:
        return None

    if isinstance(v, float) and math.isnan(v):
        return None

    if isinstance(v, str):
        s = v.strip()
        if s == "":
            return None
        if s.lower() in {"nan", "none", "null"}:
            return None
        return s

    return v


def _to_float(v: Any) -> float | None:
    """Best-effort float conversion; returns None if missing/invalid."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v)
        except ValueError:
            return None
    return None


def validate_raw_csv(csv_path: str) -> List[RawAnimalRow]:
    """
    Read CSV, normalize values, apply simple defaulting policies,
    then validate each row with Pydantic.

    Policies:
    - name: fill missing -> "Unknown"
    - breed: fill missing -> "Unknown"
    - age_years: fill missing/invalid -> 0.0
    - outcome_type: keep None if missing
    - outcome_date: keep None if missing
    """
    rows: List[RawAnimalRow] = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            clean: Dict[str, Any] = {k: _clean_cell(v) for k, v in row.items()}

            # --- Defaulting / normalization policies ---
            if clean.get("name") is None:
                clean["name"] = "Unknown"

            if clean.get("breed") is None:
                clean["breed"] = "Unknown"

            # age_years sometimes arrives as "", "nan", etc.
            age = _to_float(clean.get("age_years"))
            clean["age_years"] = 0.0 if age is None else age

            # If someone typed outcome_type as empty, keep None (optional field)
            # (RawAnimalRow already allows None for outcome_type/outcome_date)
            # ---------------------------------------------------------------

            record = RawAnimalRow(**clean)
            rows.append(record)

    return rows
