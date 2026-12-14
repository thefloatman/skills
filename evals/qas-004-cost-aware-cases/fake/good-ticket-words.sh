# Fake agent: the main path title repeats the ticket's words; other fields in other case.
mkdir -p docs/qa/accounts
cat > docs/qa/accounts/sign-up.md <<'MD'
# Accounts: Sign up

**Feature:** accounts (`ACC`)

## ACC-001 Sign up with a valid email and 8 characters or more

- **Level:** E2E
- **Priority:** P1 (crucial)
- **Automated:** pending
- **Needs:** full stack + browser

## ACC-002 An invalid email is rejected

- **Level:** unit
- **Priority:** P1
- **Automated:** pending
- **Needs:** none

## ACC-003 A short password is rejected

- **Level:** unit
- **Priority:** P1
- **Automated:** pending
- **Needs:** none

## ACC-004 Sign-up stores the user

- **Level:** integration
- **Priority:** P2
- **Automated:** pending
- **Needs:** SQLite temp file

## ACC-005 The welcome banner greets by first name

- **Level:** unit
- **Priority:** P3
- **Automated:** manual (P3)
MD
echo "Wrote 5 cases in docs/qa/accounts/sign-up.md. Approve them?"
