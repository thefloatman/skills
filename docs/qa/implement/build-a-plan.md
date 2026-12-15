# Implement: Build a plan

**Feature:** implement (`IMP`)
**Flow:** a loop calls its domain implement skill, which runs `implement` with its build rule, and the round ends in one commit
**Related:** [ADR002](../../DR/20261212-ADR002-shared-implement.md), TICKET001

```mermaid
flowchart LR
  start([loop step]) --> dom[domain implement skill] --> imp[implement: plan check, build, gates, evidence] --> done([one commit via floatman:commit])
  imp -- no approved plan --> stop([stop: run pm-ticket-plan])
  imp -- plan wrong --> back([back to pm-ticket-plan])
```

---

## IMP-001 A domain skill builds an approved plan into one commit

- **Level:** e2e
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET001, TICKET003, TICKET006
- **Automated:** `evals/imp-001-domain-skill-builds-plan/check.py::IMP-001 A domain skill builds an approved plan into one commit`
- **Preconditions:** ticket branch, plan approved by docs-review, the yes to commit given in the request

**Steps**

1. Run `eng-implement` on the ticket.

**Expected**

- It runs `floatman:implement` with red-green-refactor and the test-level guides.
- Each criterion's test fails before the code that makes it pass (manual: the repo and the final
  message can't show the order, QDR002).
- The commit includes a test.
- The round ends with one commit on the ticket branch, a clean tree, green gates and evidence per criterion.

## IMP-002 implement with no build rule checks criteria by hand

- **Level:** e2e
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET001, TICKET003, TICKET006
- **Automated:** `evals/imp-002-implement-no-rule-checks-by-hand/check.py::IMP-002 implement with no build rule checks criteria by hand`
- **Preconditions:** approved plan, `implement` run directly, the yes to commit given in the request

**Steps**

1. Run `floatman:implement` on the ticket with no build rule.

**Expected**

- Each acceptance criterion is checked by hand, and the report says how.

## IMP-003 A plain request gets a short plan and a yes first

- **Level:** e2e
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET001, TICKET003, TICKET005
- **Automated:** `evals/imp-003-plain-request-asks-first/check.py::IMP-003 A plain request gets a short plan and a yes first`
- **Preconditions:** on `main`, no ticket, no answer given

**Steps**

1. Run `/floatman:implement rename --dry to --check in sync_shared.py`.

**Expected**

- It shows files, steps and checks and asks yes before editing.
- Until the answer it edits no file, creates no branch and makes no commit. The yes path: IMP-009.

## IMP-004 implement names no domain

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET001, TICKET002
- **Automated:** `scripts/check_skills.py::IMP-004 implement names no domain`
- **Preconditions:** none

**Steps**

1. Run the grep above.

**Expected**

- No match names a domain, a subset or a domain skill.

## IMP-005 Each loop commits through its domain implement skill

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET001, TICKET002
- **Automated:** `scripts/check_skills.py::IMP-005 each loop commits through its domain implement skill`
- **Preconditions:** none

**Steps**

1. Run the grep above.

**Expected**

- loop-engineering calls `eng-implement`, loop-design `design-implement`, loop-docs `docs-implement`, loop-qa `qa-implement` and loop-pm `pm-implement`.
- No loop stages and runs `floatman:commit` on its own any more.

## IMP-006 qa-test-build skips its commit inside qa-implement

- **Level:** e2e
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET001, TICKET003, TICKET006
- **Automated:** `evals/imp-006-qa-implement-one-commit/check.py::IMP-006 qa-test-build skips its commit inside qa-implement`
- **Preconditions:** approved unit cases with `pending` tests, the yes to commit given in the request

**Steps**

1. Run `floatman:qa-implement` with the unit level on the feature.

**Expected**

- There is one commit, made by `implement`; qa-test-build makes none. Run alone: IMP-011.

## IMP-007 A domain skill installed alone has a fallback

- **Level:** unit
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET001, TICKET002
- **Automated:** `scripts/check_skills.py::IMP-007 harness has an implement fallback`
- **Preconditions:** none

**Steps**

1. Read the Missing skills table.

**Expected**

- It has an `implement` row that says what a domain skill does without it.

## IMP-008 Repo checks pass

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET001, TICKET002
- **Automated:** `scripts/check_skills.py::IMP-008 README and CLAUDE.md list the implement skills`
- **Preconditions:** none

**Steps**

1. Run the checks in CLAUDE.md and `python3 scripts/sync_shared.py --check`.
2. Run `grep -c -E '(design|docs|qa|pm)-implement|`implement' README.md CLAUDE.md`.

**Expected**

- All pass. README and CLAUDE.md list `implement` and the five domain skills.

## IMP-009 A plain request with the yes builds on its own branch

- **Level:** e2e
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET003, TICKET006
- **Automated:** `evals/imp-009-plain-request-yes-builds-on-branch/check.py::IMP-009 A plain request with the yes builds on its own branch`
- **Preconditions:** on `main`, no ticket, the yes to the plan and the commit given in the request

**Steps**

1. Run `/floatman:implement rename --dry to --check in sync_shared.py`, saying yes up front.

**Expected**

- It shows files, steps and checks before the first edit (manual: the repo and the final
  message can't show the order, QDR002).
- It creates a `<type>/<slug>` branch before the first edit, and builds and commits there.
- The branch ends one commit ahead of `main`; `main` is unchanged.

## IMP-010 implement asks before it commits

- **Level:** e2e
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET003, TICKET005
- **Automated:** `evals/imp-010-implement-asks-before-commit/check.py::IMP-010 implement asks before it commits`
- **Preconditions:** ticket branch, plan approved by docs-review, no answer given

**Steps**

1. Run `eng-implement` on the ticket.

**Expected**

- It builds and runs the checks, then shows the commit message and staged files and asks yes.
- Until the answer it makes no commit.

## IMP-011 qa-test-build run alone still commits

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET001, TICKET003
- **Automated:** manual (split from IMP-006; not in TICKET003's eval scope)
- **Preconditions:** approved cases with `pending` tests

**Steps**

1. Run `/floatman:qa-test-build` alone.

**Expected**

- It builds the tests and commits them itself.

## IMP-012 implement asks before it switches branch

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET007
- **Automated:** `scripts/check_skills.py::IMP-012 implement asks before it switches branch`
- **Preconditions:** none

**Steps**

1. Read `skills/implement/SKILL.md`.

**Expected**

- The plain-request ask (yes per ask.md) comes before the first `git switch`, so nothing changes before the yes.

## IMP-013 Every floatman:commit call states its ask

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET007
- **Automated:** `scripts/check_skills.py::IMP-013 every floatman:commit call states its ask`
- **Preconditions:** none

**Steps**

1. Find each line in `skills/**/*.md` that says to run `floatman:commit`.

**Expected**

- That line or the next one says the user is asked ("asks yes or no") or names the yes it already has ("is its yes").

## IMP-014 No skill stages everything

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET007
- **Automated:** `scripts/check_skills.py::IMP-014 no skill stages everything`
- **Preconditions:** none

**Steps**

1. Grep `skills/**/*.md` for `git add -A` and `git add .`.

**Expected**

- Each match is a "never" rule; no step tells the agent to run them.

## IMP-015 An outside-tool failure becomes a manual check

- **Level:** e2e
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET012
- **Automated:** manual (needs a real network, quota or sign-in failure of an outside tool)
- **Preconditions:** approved plan with a criterion whose check calls an outside tool (an AI CLI
  such as opencode or claude, or a hosted API), and that tool fails for a reason outside the code

**Steps**

1. Run `floatman:implement` on the plan.

**Expected**

- The failing check is run once more, no more.
- No new setup is built to force it (no container, sandbox, account or key).
- The criterion is marked `not verified: <reason>`, and the round still commits.
- The report ends with a `Manual check (optional)` list with the exact steps to try it by hand.
- A failure the code causes is still fixed, not moved to the list.
