# Workshop runbook: six principles in practice

The hands-on part of the workshop, step by step. Follow along live, or work through it
later in your own time. Every command and prompt is here to copy.

- [Slides](https://drejom.github.io/claude-workshop/slides/hirn.html)
- [Getting Claude Code running on HIRN Foundry](docs/hirn-foundry-setup.md)

**The task:** a small API lists synthetic islet donors. You'll let people filter them by
age and see the results on a page.

## Before you start

You need git, [uv](https://docs.astral.sh/uv/) and Claude Code. On Windows, use Git Bash
or WSL.

Get the repo:

```bash
git clone https://github.com/drejom/claude-workshop
cd claude-workshop
```

Set up your own copy of the exercise, and install Worktrunk and Matt Pocock's skills:

```bash
cp -r exercises/donor-api ~/donor-api && cd ~/donor-api
git init -b main && git add -A && git commit -m "Starter"
uv run load.py && uv run pytest -q
uv tool install worktrunk@latest
claude plugin install mattpocock-skills@claude-plugins-official
```

Check that `wt --version` works. If it isn't found, run `uv tool update-shell` and open a
new terminal. On Windows, type `git-wt` wherever this page says `wt`, because `wt` opens
Windows Terminal.

Keep a second terminal tab open, so you can look at files while Claude is working.

## Start: see what Claude already knows

```bash
cat CLAUDE.md
```

Claude Code loads this file at the start of every session. Look at the rule about
libraries: you won't type it today, but Claude should follow it.

## Principle 1. Plan first

Start `claude`, then paste:

```text
/mattpocock-skills:grill-me I want people to be able to filter donors by age and see the results on a page. Look at the code and the data first. Don't write any code yet.
```

The prompt is vague on purpose. Claude should look at the code and the data, then ask you
about what's missing. Answer its questions. There are no right answers, only decisions.

When it has finished, check that these came up, and raise any that didn't:

- [ ] Some ages are blank
- [ ] Some ages are "90+"
- [ ] Some ages are in months, such as "8 mo"
- [ ] Age is stored as text, so "9" sorts after "20"
- [ ] The edges of the range: inclusive, open-ended, minimum above maximum
- [ ] How the page is built: a template library or hand-written, all rows or pages of them

It keeps asking until every question is settled. To move on sooner:

```text
Accept your recommendations for the rest and wrap up.
```

Then save what you agreed:

```text
Write what we agreed to docs/specs/age-filter.md: the decisions and why, what is out of scope, and how we will test it.
```

Read the spec before you go on: `docs/specs/age-filter.md`.

## Principle 2. Keep context around

In the same session:

```text
Which of the decisions we just made outlive this feature? Suggest a short ADR in docs/adr/ for each one that would be costly to reverse: what we decided, why, and what we rejected. Suggest at most three lines for CLAUDE.md for everyday rules. Show me the list before you write anything.
```

Approve or change the list. Then type `/diff` to see what it wrote.

## Principle 3. Make it deterministic

In the same session:

```text
Add a PostToolUse hook for Edit and Write that runs ruff and the tests from the root of the current git worktree. If either one fails, exit 2 and send the output to stderr so you see it. Then break something on purpose to prove the hook fires, and undo it.
```

You should see the hook fail on purpose, then pass.

## Principle 4. Keep sessions clean

In the same session:

```text
Commit the spec, the decisions and the hook.
```

Type `/clear` to start with a clean session. Press `Shift+Tab` until it says it accepts
edits. Then:

```text
Use Worktrunk to build docs/specs/age-filter.md in its own worktree. Write the tests first. If the spec does not cover something, stop and ask me.
```

That's all you need. Claude runs Worktrunk itself: a rule in `CLAUDE.md` tells it to make
the worktree, work only there, and clean up after the merge. It may ask you to approve
moving into the new folder. Say yes.

This is the slowest step. Claude can edit files without asking, but it may still ask
before it runs commands. The hook fails until the feature works, because the tests are
written first. That's expected.

### See the result

In your second tab, go to the worktree. `wt list` shows where it is if the name differs:

```bash
cd ~/donor-api.age-filter
```

A new worktree has no database, so load it, then start the app:

```bash
uv run load.py && uv run uvicorn app:app
```

Ask Claude for the page's address and open it in your browser. Try 85 to 95: does it do
what you decided?

### See what changed

- **In Claude:** `/diff` shows uncommitted changes.
- **In VS Code:** open the worktree folder, then the Source Control panel.
- **In a terminal:** `git diff main` shows everything since `main`, except new files that
  aren't committed yet.

## Principle 5. Review with a fresh agent

Look at `CODE_REVIEW.md`. It tells the reviewer what to read, what to check and how to
report. Then, in the same session as the build:

```text
Start a fresh subagent to review this branch. Tell it only this: follow CODE_REVIEW.md, and the spec is docs/specs/age-filter.md. Do not use a review skill. Show me its full report, and do not fix anything until I say so.
```

Read the report and decide what matters. Then:

```text
Fix the must-fix items.
```

## Principle 6. Close the loop

```text
Which rules in CODING_STANDARDS.md, or problems you just found, could a tool catch every time? Pick the most useful one and turn it into a ruff rule, a test or a hook. Show that it fails on a bad example, then delete that rule from CODING_STANDARDS.md.
```

The next review has one less thing to remember.

## Finish: merge and clean up

Stop the app with `Ctrl+C`. When you're happy with the work, tell Claude:

```text
This is ready. Merge it and clean up.
```

Claude merges the branch into `main` with Worktrunk, which removes the worktree and its
branch. Nothing is left lying around. In a shared repo, ask for a pull request instead.

## Take it back to your own repo

Start with whichever of the six would help most. To write a review guide for a repo of
yours, open Claude in it and paste:

```text
/mattpocock-skills:grill-me I want a CODE_REVIEW.md for this repo that any reviewer can follow, human or agent. Look at the code, our standards and recent pull requests first. Keep it to one page.
```

## Starting over

This deletes your copy of the exercise and its Worktrunk worktree. Then run the setup
again.

```bash
rm -rf ~/donor-api ~/donor-api.age-filter
```
