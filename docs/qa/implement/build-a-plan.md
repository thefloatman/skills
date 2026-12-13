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
- **Tickets:** TICKET001
- **Automated:** manual (skills are Markdown run by an agent; no harness runs them)
- **Preconditions:** ticket branch, plan approved by docs-review

**Steps**

1. Run `eng-implement` on the ticket.

**Expected**

- It runs `floatman:implement` with red-green-refactor and the test-level guides.
- The round ends with one commit on the ticket branch, a clean tree, green gates and evidence per criterion.

## IMP-002 implement with no build rule checks criteria by hand

- **Level:** e2e
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET001
- **Automated:** manual (agent-run skill)
- **Preconditions:** approved plan, `implement` run directly

**Steps**

1. Run `floatman:implement` on the ticket with no build rule.

**Expected**

- Each acceptance criterion is checked by hand, and the report says how.

## IMP-003 A plain request gets a short plan and a yes first

- **Level:** e2e
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET001
- **Automated:** manual (agent-run skill)
- **Preconditions:** on `main`, no ticket

**Steps**

1. Run `/floatman:implement rename --dry to --check in sync_shared.py`.

**Expected**

- It shows files, steps and checks and asks yes before editing.
- On yes it creates a `<type>/<slug>` branch, then builds and commits there.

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
- **Tickets:** TICKET001
- **Automated:** manual (agent-run skill)
- **Preconditions:** approved cases with `pending` tests

**Steps**

1. Run loop-qa on a feature, then run `/floatman:qa-test-build` alone.

**Expected**

- Inside loop-qa there is one commit, made by `implement`.
- Run alone, qa-test-build still commits.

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
