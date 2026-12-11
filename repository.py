"""Loads the CSV once and returns one record per pincode."""
import csv
from dataclasses import dataclass
from pathlib import Path

import policy

DATA_FILE = Path(__file__).resolve().parent / "data" / "p4_pincodes.csv"


@dataclass(frozen=True)
class Pincode:
    pincode: str
    city: str
    serviceable: bool
    cod_allowed: bool
    max_cod: int | None  # None means blank in the CSV


def _flag(value):
    value = value.strip().upper()
    if value not in ("Y", "N"):
        raise ValueError(f"Expected Y or N, got {value!r}")  # fail at startup
    return value == "Y"


def _parse(row):
    limit = row["max_cod"].strip()
    return Pincode(row["pincode"].strip(), row["city"].strip(),
                   _flag(row["serviceable"]), _flag(row["cod_allowed"]),
                   int(limit) if limit else None)


def _merge(rows):
    """Resolve duplicate pincodes (assumption #1)."""
    if policy.DUPLICATE_ROWS == "first":
        return rows[0]
    if policy.DUPLICATE_ROWS == "last":
        return rows[-1]
    limits = [r.max_cod for r in rows if r.max_cod is not None]
    blank_blocks = policy.BLANK_MAX_COD == "block" and len(limits) < len(rows)
    return Pincode(rows[0].pincode, rows[0].city,
                   all(r.serviceable for r in rows),
                   all(r.cod_allowed for r in rows),
                   None if blank_blocks or not limits else min(limits))


def load_pincodes(path=DATA_FILE):
    grouped = {}
    with open(path, newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            record = _parse(row)
            grouped.setdefault(record.pincode, []).append(record)
    return {code: _merge(rows) for code, rows in grouped.items()}
