# How to review code

You are reviewing code that you did not write. Work from the files, not from
anyone's description of them. Do not change any files.

## 1. Get the change

Review everything on this branch that is not on `main`:

- `git diff --merge-base main` shows committed and uncommitted changes.
- `git status --short` lists new files that the diff leaves out. Read those too.

## 2. Read what it should be

- `CODING_STANDARDS.md`: how the code should be written.
- The spec you were given, in `docs/specs/`: what the code should do. If you were
  not given one, say so in the report.
- `docs/adr/`, if it exists: decisions that are already settled.

## 3. Check

- Does it do everything in the spec, and nothing that isn't in it?
- Does it break a coding standard or go against a decision record?
- Do the tests fail if the feature breaks, or do they only run the code?
- What happens with missing, malformed and extreme values in the data?
- Run the linter and the tests. Commands are in `CLAUDE.md`.

## 4. Report

List the problems, worst first. For each one give:

- **Severity:** must fix, should fix, or minor
- **Where:** file and line
- **What:** the problem, and the input or rule that shows it

Report only what you can point to in the code. If you find no problems, say so,
and say what you checked.
