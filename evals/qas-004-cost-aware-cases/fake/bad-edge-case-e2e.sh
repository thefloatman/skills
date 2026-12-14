# Fake agent: tests the email rule end to end, a second e2e case.
mkdir -p docs/qa/accounts
cat > docs/qa/accounts/sign-up.md <<'MD'
# Accounts: Sign up

**Feature:** accounts (`ACC`)

## ACC-001 A visitor signs up and lands signed in

- **Level:** e2e
- **Priority:** P1
- **Automated:** pending
- **Needs:** full stack + browser

## ACC-002 An invalid email is rejected

- **Level:** e2e
- **Priority:** P1
- **Automated:** pending
- **Needs:** full stack + browser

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
