"""Load the synthetic donor CSV into a local SQLite file."""

import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).parent
CSV_PATH = ROOT / "data" / "donors.csv"
DB_PATH = ROOT / "donors.db"

SCHEMA = """
DROP TABLE IF EXISTS donors;
CREATE TABLE donors (
    donor_id  TEXT PRIMARY KEY,
    age       TEXT,
    sex       TEXT,
    bmi       REAL,
    hba1c     REAL,
    diabetes  TEXT,
    islet_ieq INTEGER
);
"""


def load(csv_path: Path = CSV_PATH, db_path: Path = DB_PATH) -> int:
    """Rebuild the donors table from the CSV and return the row count."""
    with csv_path.open(newline="") as f:
        rows = [
            {key: value or None for key, value in row.items()}
            for row in csv.DictReader(f)
        ]
    conn = sqlite3.connect(db_path)
    with conn:
        conn.executescript(SCHEMA)
        conn.executemany(
            "INSERT INTO donors VALUES "
            "(:donor_id, :age, :sex, :bmi, :hba1c, :diabetes, :islet_ieq)",
            rows,
        )
    conn.close()
    return len(rows)


if __name__ == "__main__":
    sys.stdout.write(f"Loaded {load()} donors into {DB_PATH.name}\n")
