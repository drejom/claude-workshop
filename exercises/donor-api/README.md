# Donor API: workshop starter

A small API over 120 **synthetic** islet donors. No row describes a real person.

You need [uv](https://docs.astral.sh/uv/) and git. Get the workshop repo, then copy this
folder out of it, so that it is a repo of its own:

```bash
git clone https://github.com/drejom/claude-workshop
cd claude-workshop
cp -r exercises/donor-api ~/donor-api
cd ~/donor-api
git init -b main && git add -A && git commit -m "Starter"
uv run load.py
uv run pytest -q
claude
```

To see it running: `uv run uvicorn app:app --reload`, then open
<http://localhost:8000/docs>. On Windows, use Git Bash or WSL.

The task: let people filter donors by age and see the results on a page. Every step
and prompt is in the
[runbook](https://github.com/drejom/claude-workshop/blob/main/WORKSHOP_RUNBOOK.md).
