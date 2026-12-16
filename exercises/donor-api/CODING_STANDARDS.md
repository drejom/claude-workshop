# Coding standards

What a reviewer checks. If a tool can check it, move it into the tool and delete
it from here.

## Database

- Pass values to SQL as parameters. Never build SQL from strings.
- The API opens the database read-only.

## Python

- Every function in `app.py` and `load.py` has type annotations.
- No `print()`.
- Handlers stay thin: parse the request, call one query, return.

## API

- Validate input at the edge. Bad input gets a 422 with a message that says what
  to change.
- Every endpoint has a test for the normal case and for bad input.

## Web pages

- Every form field has a label.
- Never put unescaped data into HTML.
