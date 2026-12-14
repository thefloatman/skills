# Product Spec: QA skills weigh the cost of each automated test

**Ticket:** story `qa-test-cost` (tickets come from pm-ticket-split)
**Status:** Approved
**Date:** December 14, 2026
**Authors:** thefloatman, Claude
**Related:** [QDR003](../../DR/20261214-QDR003-cost-aware-test-automation.md), [shared/qa/README.md](../../../shared/qa/README.md)

---

## Problem

The QA skills automate every case they write, at "the lowest level that proves it". Nothing
weighs what a test costs to run: the services it needs, the setup, how slow or flaky it is. A
repo can end up with many heavy tests that try to cover everything, when a few cheap tests on
the crucial cases would protect it better. Priority (P1 to P3) is on every case but means
nothing, and no case says what it needs to run.

## Users & Goals

- **The person approving test cases** wants to see what each automated test costs before saying
  yes, and to see that only crucial cases get the expensive tests.
- **Anyone running the tests** wants a suite that runs fast with few dependencies: most tests
  need nothing, a few need a local service, and only crucial happy paths need the full stack.

## Scope

- In:
  - The test pyramid as rules in `shared/qa/README.md` and the level guides
    (`test-levels/unit.md`, `integration.md`, `e2e.md`, both copies).
  - A `Needs:` line on each case (`TEMPLATE-flow.md`), required on new automated cases.
  - Priority meaning and what it decides: P1 always automated, P2 at unit or integration only,
    P3 `manual (P3)`.
  - `qa-test-cases` applies the rules when it writes cases; `qa-test-build` checks them again
    when it builds, and stops when a test turns out heavier than its `Needs:`.
  - The `tests` criterion of `eng-review` flags tests that break the rules.
  - `pm-upgrade-project` adds the new README and template to a repo set up before.
- Out:
  - Auditing tests that already exist (a later idea).
  - A ratio target (70/20/10) or any metric report.
  - Measuring real run time or flakiness.

## User Flows

The test pyramid this story puts into the skills:

| Test layer | What to cover | Dependency level |
|---|---|---|
| Unit | Edge cases, math, validation rules, isolated logic. | None (faked or stubbed) |
| Integration / API | Service communication, database queries, contract checks. | Low (test containers, local database) |
| End-to-end (e2e) | Only the crucial happy paths (sign up, checkout, the core workflow). | High (full stack) |

```mermaid
flowchart TD
  ac[acceptance criterion or behavior] --> prio{priority}
  prio -- P3 --> manual([case written, Automated: manual P3])
  prio -- P1 or P2 --> level[lowest level that proves it]
  level --> e2e{e2e?}
  e2e -- "yes: only the main path of a crucial flow (P1)" --> needs
  e2e -- "P2, or not the main path" --> down[move down to integration or unit] --> needs
  e2e -- no --> needs[write Needs: what must run]
  needs --> approve([cases approved])
  approve --> build[qa-test-build builds it]
  build -- "needs more than Needs: says" --> ask{ask the user}
  ask --> |move down a level| build
  ask --> |keep, update Needs:| done
  ask --> |leave manual| manual
  build -- fits --> done([test recorded in Automated:])
  done --> review[eng-review tests reviewer checks level, Needs:, e2e on crucial flows]
```
*Cost is decided when a case is written and checked again when it is built; the review checks it a third time.*

## Requirements

1. `shared/qa/README.md` holds the pyramid table above and these rules; `pm-init-project` copies
   it to target repos as today.
2. Priority: P1 = a crucial case (a core flow such as sign up or checkout, or a rule whose failure
   stops the product); P2 = important, not core; P3 = nice to check.
3. P1 cases are always automated. P2 cases are automated at unit or integration only, never e2e.
   P3 cases are written with `Automated: manual (P3)`.
4. A **Crucial flow** is a flow whose main-path case is P1. Only a crucial flow gets an e2e test,
   at most one, on its main path.
5. Each new automated case has `Needs:`: free text naming what must run (`none`,
   `postgres container`, `full stack + browser`). A unit test has `none`.
6. `qa-test-cases` sets priority, level and `Needs:` by these rules; the approval shows them.
7. `qa-test-build` stops when a test needs more than its `Needs:` says, and asks: move it down a
   level (saying what that takes), keep it and update `Needs:`, or leave it `manual`.
8. The `tests` reviewer in `eng-review` flags: a test above its case's level, a new heavy
   dependency not in `Needs:`, an e2e test outside a crucial flow, a new automated case without
   `Needs:`.
9. Existing cases without `Needs:` stay valid; the rules apply to cases written from now on.
10. `pm-upgrade-project` offers the new README and template to repos set up before.

## Acceptance Criteria

- Given a ticket with a core flow and edge cases, When `qa-test-cases` writes its cases, Then the
  edge cases are unit P1 or P2 with `Needs: none`, the core flow's main path is one e2e P1 case,
  and no other case is e2e.
- Given a P3 behavior, When its case is written, Then it has `Automated: manual (P3)`.
- Given a P2 case written as e2e, When the cases are checked, Then it is moved to integration or
  unit.
- Given a case with `Needs: none`, When `qa-test-build` finds the test needs a database, Then it
  stops and asks with the three choices.
- Given a round whose test starts a service its case's `Needs:` does not name, When `eng-review`
  runs, Then the `tests` reviewer reports it.
- Given a repo set up before this story, When `pm-upgrade-project` runs, Then it offers the new
  README and template.

## Open Questions

None: all decided in the grilling of December 14, 2026 (QDR003).

## Terms

- **Crucial flow**: a flow whose main-path case is P1; the only kind that gets an e2e test.
- **Needs**: a case's line naming what its test needs to run.
