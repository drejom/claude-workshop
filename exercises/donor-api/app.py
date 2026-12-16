"""A small read-only API over the synthetic donor table."""

import sqlite3
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

from load import DB_PATH

app = FastAPI(title="Donor API (synthetic data)")


def get_db() -> Iterator[sqlite3.Connection]:
    """Open the donor database read-only for one request."""
    conn = sqlite3.connect(
        f"{DB_PATH.as_uri()}?mode=ro", uri=True, check_same_thread=False
    )
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


Db = Annotated[sqlite3.Connection, Depends(get_db)]


@app.get("/donors")
def list_donors(db: Db) -> list[dict]:
    """Return every donor."""
    rows = db.execute("SELECT * FROM donors ORDER BY donor_id")
    return [dict(row) for row in rows]


@app.get("/donors/{donor_id}")
def get_donor(donor_id: str, db: Db) -> dict:
    """Return one donor, or 404."""
    row = db.execute(
        "SELECT * FROM donors WHERE donor_id = ?", (donor_id,)
    ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Donor not found")
    return dict(row)
