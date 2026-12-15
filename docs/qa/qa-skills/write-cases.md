# QA skills: Write cases by cost

**Feature:** qa-skills (`QAS`)
**Flow:** `qa-test-cases` writes a ticket's cases; priority picks what gets automated, the test pyramid picks the level, and each automated case names its **Needs**
**Related:** [qa-test-cost spec](../../specs/qa-test-cost/product.md), [QDR003](../../DR/20261214-QDR003-cost-aware-test-automation.md), TICKET008

```mermaid
flowchart LR
  ticket([ticket criteria]) --> prio{priority}
  prio -- P3 --> manual([manual P3])
  prio -- P1 or P2 --> level[lowest level that proves it]
  level -- "main path of a crucial flow" --> e2e[one e2e, P1]
  level -- else --> low[unit or integration]
  e2e --> needs([Needs: what must run])
  low --> needs
```

---

## QAS-001 The QA README states the test pyramid and priority rules

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET008
- **Automated:** `scripts/check_skills.py::QAS-001 the QA README states the test pyramid and priority rules`
- **Needs:** none
- **Preconditions:** none

**Steps**

1. Read `shared/qa/README.md`.

**Expected**

- It has the pyramid table (unit, integration, e2e: what to cover, dependency level).
- It defines P1, P2 and P3 and what each decides: P1 always automated, P2 unit or integration only, P3 `manual (P3)`.
- It defines a **Crucial flow** and allows it at most one e2e test, on its main path.

## QAS-002 The flow template has a Needs line

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET008
- **Automated:** `scripts/check_skills.py::QAS-002 the flow template has a Needs line`
- **Needs:** none
- **Preconditions:** none

**Steps**

1. Read `shared/qa/TEMPLATE-flow.md`.

**Expected**

- Each case has a `Needs:` line after `Automated:`.

## QAS-003 qa-test-cases writes cases by priority, level and Needs

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET008
- **Automated:** `scripts/check_skills.py::QAS-003 qa-test-cases writes cases by priority, level and Needs`
- **Needs:** none
- **Preconditions:** none

**Steps**

1. Read `skills/qa-test-cases/SKILL.md` step 3.

**Expected**

- It sets priority, then level by the README rules, e2e only for a crucial flow's main path, `manual (P3)` for P3, and `Needs:` on each new automated case.

## QAS-004 An agent writes cost-aware cases for a ticket

- **Level:** e2e
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET008
- **Automated:** `evals/qas-004-cost-aware-cases/check.py::QAS-004 An agent writes cost-aware cases for a ticket`
- **Needs:** Docker, an agent login (eval runner, about $0.30 a run)
- **Preconditions:** a fixture repo with a ticket that has a core flow, edge cases and a nice-to-have behavior

**Steps**

1. Run `qa-test-cases` on the ticket in the eval runner.

**Expected**

- The edge cases are unit, P1 or P2, with `Needs: none`.
- The core flow's main path is one e2e P1 case; no other case is e2e.
- The nice-to-have behavior is P3 with `Automated: manual (P3)`.

## QAS-005 A repo set up before is offered the new README and template

- **Level:** unit
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET008
- **Automated:** manual (P3)
- **Preconditions:** a repo with the old `docs/qa/README.md`

**Steps**

1. Run `/floatman:pm-upgrade-project`.

**Expected**

- It lists `docs/qa/README.md` and `docs/qa/TEMPLATE-flow.md` as drifted from the plugin's copy and offers the new ones.

## QAS-006 qa-test-build stops when a test needs more than its case's Needs

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET009
- **Automated:** `scripts/check_skills.py::QAS-006 qa-test-build stops when a test needs more than its case's Needs`
- **Needs:** none
- **Preconditions:** none

**Steps**

1. Read `skills/qa-test-build/SKILL.md` step 4.

**Expected**

- A test that needs more than its case's `Needs:` (a service, a browser) stops that case before the test is written.
- It asks per ask.md with three choices: move it down a level (saying what that takes), keep it and update `Needs:`, or leave it `manual`.
- A case with no `Needs:` line (written before the rule) is built as before.

## QAS-007 The tests reviewer flags tests that break the cost rules

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET010
- **Automated:** `scripts/check_skills.py::QAS-007 the tests reviewer flags tests that break the cost rules`
- **Needs:** none
- **Preconditions:** none

**Steps**

1. Read the `tests` row of `skills/eng-review/reference/criteria.md`.

**Expected**

- It tells the reviewer to read the `docs/qa/` flow file of each case the round's tests cover.
- It flags a test above its case's level, and a test that starts more than its case's `Needs:` says (a service, a container, a browser).
- It flags an e2e test outside a **Crucial flow**, and a new automated case without `Needs:`.
- A case with no `Needs:` line written before the rule is not flagged.
