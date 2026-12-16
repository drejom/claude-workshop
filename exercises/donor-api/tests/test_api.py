"""Tests run against a temporary database, never donors.db."""

import sqlite3

import pytest
from fastapi.testclient import TestClient

from app import app, get_db
from load import load


@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "test.db"
    load(db_path=db_path)

    def test_db():
        conn = sqlite3.connect(db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        yield conn
        conn.close()

    app.dependency_overrides[get_db] = test_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_lists_every_donor(client):
    assert len(client.get("/donors").json()) == 120


def test_gets_one_donor(client):
    assert client.get("/donors/SYN-001").json()["donor_id"] == "SYN-001"


def test_unknown_donor_is_404(client):
    assert client.get("/donors/NOPE").status_code == 404
