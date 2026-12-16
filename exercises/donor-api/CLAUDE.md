# Donor API

A small read-only API over synthetic islet donors. FastAPI, SQLite, pytest, ruff.

## Commands

- Load the CSV into SQLite: `uv run load.py` (needed once in each new worktree)
- Run the API: `uv run uvicorn app:app --reload`
- Test: `uv run pytest -q`
- Lint: `uv run ruff check .`

## Rules

- Follow `CODING_STANDARDS.md`.
- Reviews follow `CODE_REVIEW.md`, in a fresh subagent.
- Before writing custom code, look for a maintained library. Read its docs or
  source for the version we would install. Don't work from memory.
- Build each feature in its own worktree. Use Worktrunk (`wt`) to create it on a branch
  named after the spec, then move into it and work only there.
- Don't merge until I say it's ready. Then use `wt merge main`, which also removes the
  worktree and its branch.
- Specs live in `docs/specs/`.
- Decisions that outlive a feature live in `docs/adr/`. Read them before you
  propose a design, and don't reopen one unless I ask.
