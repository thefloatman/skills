#!/usr/bin/env bash
# QAS-004 fixture: a sign-up ticket with a core flow, two edge cases and a nice-to-have.
set -euo pipefail
source "$(dirname "$0")/../_fixture/base.sh"
mkdir -p app
cat > app/signup.py <<'PY'
"""Sign-up: validate the form, store the user in SQLite, greet them."""
import re
import sqlite3


def valid_email(email: str) -> bool:
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))


def valid_password(password: str) -> bool:
    return len(password) >= 8


def sign_up(db: sqlite3.Connection, name: str, email: str, password: str) -> str:
    if not valid_email(email) or not valid_password(password):
        raise ValueError("invalid form")
    db.execute("insert into users(name, email) values (?, ?)", (name, email))
    return f"Welcome, {name.split()[0]}!"
PY
cat > docs/tickets/TICKET002-b2c3d4e-sign-up.md <<'MD'
---
id: b2c3d4e
title: TICKET002 - app: sign up with email
status: open
labels: [type:feature, subset:engineering, story:accounts, app]
created: 2026-12-14
---
As a visitor, I want to sign up with my name, email and password, so that I get an account.

Acceptance:
- Given the sign-up page, When I submit a name, a valid email and a password of 8 characters or more, Then my account is stored and I land on the home page signed in.
- Given an email without "@" or a domain, When I submit, Then the form shows "Enter a valid email" and nothing is stored.
- Given a password under 8 characters, When I submit, Then the form shows "Use at least 8 characters" and nothing is stored.
- Given I signed up, Then the welcome banner greets me by my first name (nice to have).

Technical notes:
- Code: app/signup.py (valid_email, valid_password, sign_up), SQLite users table, the web form posts to /signup.

## Comments
MD
cat >> AGENTS.md <<'MD'
| integration | `python3 -m pytest tests/integration` | pytest + SQLite in a temp file |
| e2e | `npx playwright test` | Playwright against the running app |
MD
git add -A && git commit -qm "app: sign-up code and TICKET002"
