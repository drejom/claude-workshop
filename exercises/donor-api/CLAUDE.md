# Donor API

A small read-only API over synthetic islet donors. FastAPI, SQLite, pytest, ruff.

## Commands

- Load the CSV into SQLite: `uv run load.py` (needed once in each new worktree)
- Run the API: `uv run uvicorn app:app --reload`
- Test: `uv run pytest -q`
- Lint: `uv run ruff check .`

## Rules

- Follow `CODING_STANDARDS.md`.
- Before writing custom code, look for a maintained library. Read its docs or
  source for the version we would install. Don't work from memory.
- Specs live in `docs/specs/`.
