# Donor API: workshop starter

A small API over 120 **synthetic** islet donors. No row describes a real person.

You need [uv](https://docs.astral.sh/uv/) and git. Copy this folder out of the
workshop repo, so that it is a repo of its own:

```bash
cp -r exercises/donor-api ~/donor-api
cd ~/donor-api
git init -b main && git add -A && git commit -m "Starter"
uv run load.py
uv run pytest -q
claude
```

To see it running: `uv run uvicorn app:app --reload`, then open
<http://localhost:8000/docs>.

The task: let people filter donors by age and see the results on a page. The
prompts for each step are on the slides.
