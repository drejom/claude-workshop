# Workshop runbook: six principles

For the presenter. Run through the slides first, then share only the terminal and
keep this file on the other screen. The prompts are the same as on the slides.

- Site, for the Zoom chat: <https://drejom.github.io/claude-workshop/>
- Slides: <https://drejom.github.io/claude-workshop/slides/hirn.html>

## Before the call

- [ ] Install Worktrunk: `brew install worktrunk && wt config shell install`
- [ ] Make the terminal font very big
- [ ] Run the setup (slide 5) from the `claude-workshop` repo:

```bash
cp -r exercises/donor-api ~/donor-api && cd ~/donor-api
git init -b main && git add -A && git commit -m "Starter"
uv run load.py && uv run pytest -q
claude plugin install mattpocock-skills@claude-plugins-official
```

## 1. Open with the rules

> Before we ask it anything, let's look at what it already knows.

```bash
cat CLAUDE.md
```

Point at the libraries rule. Nobody types it today: Claude Code loads this file at
the start of every session.

## 2. Grill (slide 6)

Start `claude`, then paste:

```text
/mattpocock-skills:grill-me I want people to be able to filter donors by age and see the results on a page. Look at the code and the data first. Don't write any code yet.
```

Answer out loud. Raise anything it misses (slide 7):

- [ ] Blank ages
- [ ] "90+"
- [ ] "8 mo"
- [ ] Age stored as text, so "9" sorts after "20"
- [ ] The edges of the range: inclusive, open-ended, minimum above maximum
- [ ] How the page is built: template library or hand-written, all rows or pages

If it suggests a library, point back to the rule in `CLAUDE.md`.

## 3. Spec (slide 6)

```text
Write what we agreed to docs/specs/age-filter.md: the decisions and why, what is out of scope, and how we will test it.
```

Open the spec file and show it.

## 4. Decisions (slide 8)

```text
Which of the decisions we just made outlive this feature? Suggest a short ADR in docs/adr/ for each one that would be costly to reverse: what we decided, why, and what we rejected. Suggest at most three lines for CLAUDE.md for everyday rules. Show me the list before you write anything.
```

Approve the list, then show what changed in `CLAUDE.md` and `docs/adr/`.

## 5. Hook (slide 9)

```text
Add a PostToolUse hook for Edit and Write that runs ruff and the tests. If either one fails, exit 2 and send the output to stderr so you see it. Then break something on purpose to prove the hook fires, and undo it.
```

Let people see it fail on purpose.

**Short of time? Stop here and talk through the rest from the slides.**

## 6. Build (slide 10)

Exit Claude, then commit:

```bash
git add -A && git commit -m "Age filter spec, decisions and check hook"
```

Build in a new worktree:

```bash
wt switch -c age-filter -x claude -- 'Build docs/specs/age-filter.md. Write the tests first. If the spec does not cover something, stop and ask me.'
```

This is the slowest step, so take questions while it runs.

## 7. Review (slide 11)

Open `CODE_REVIEW.md` and show it. Then, in the same session as the build:

```text
Start a fresh subagent to review this branch. Tell it only this: follow CODE_REVIEW.md, and the spec is docs/specs/age-filter.md. Show me its full report, and do not fix anything until I say so.
```

The reviewer follows the file, not the coding agent's version of events.

## 8. Close the loop (slide 12)

```text
Which rules in CODING_STANDARDS.md, or problems you just found, could a tool catch every time? Pick the most useful one and turn it into a ruff rule, a test or a hook. Show that it fails on a bad example, then delete that rule from CODING_STANDARDS.md.
```

Then Q&A: which of the six should we try first in our own repos?

## For later: a review guide for our own repos

```text
/mattpocock-skills:grill-me I want a CODE_REVIEW.md for this repo that any reviewer can follow, human or agent. Look at the code, our standards and recent pull requests first. Keep it to one page.
```
