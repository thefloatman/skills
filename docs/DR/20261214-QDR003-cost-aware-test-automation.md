# QDR003: Cost-aware test automation

**Status:** Accepted
**Date:** December 14, 2026
**Authors:** thefloatman, Claude
**Impacted Domain / Area:** qa skills, eng-review, target repos' `docs/qa/`
**Related:** [qa-test-cost spec](../specs/qa-test-cost/product.md)

---

## Context

The QA skills write a case for every behavior and automate each one at "the lowest level that
proves it". Nothing weighs what a test costs to run (services, setup, run time, flakiness), and
priority does not change what gets automated. Repos drift toward many heavy tests that try to
cover everything.

```mermaid
flowchart LR
  b[every behavior] --> c[a case] --> a[automated, lowest level] --> s[suite grows heavy]
```
*Today: every case is automated; cost is never part of the choice.*

## Options

### Option A: Keep automating everything, only cap e2e
- Pros: no change to cases; maximum coverage.
- Cons: integration tests pile up with their services; the suite stays slow; priority still means nothing.

### Option B: Priority and cost decide what gets automated (pyramid as rules)
- Pros: crucial cases always have a test; cheap tests dominate; each case shows its cost (`Needs:`);
  the review can check it.
- Cons: P3 behaviors are only checked by hand; one more case field.

### Option C: Option B plus a ratio target (e.g. 70/20/10)
- Pros: one number to watch.
- Cons: easy to game; says nothing about what a test needs; extra reporting.

## Outcome

Option B. P1 cases are always automated, P2 at unit or integration only, P3 is `manual (P3)`.
Only a **Crucial flow** (main-path case is P1) gets an e2e test, at most one. Each new automated
case names its **Needs**. Cost is decided in `qa-test-cases`, checked again in `qa-test-build`
(a heavier test stops and asks) and checked by the `tests` reviewer in `eng-review`.

```mermaid
flowchart LR
  b[behavior] --> p{priority}
  p -- P1 --> auto[automated, lowest level, Needs:]
  p -- P2 --> low[unit or integration, Needs:]
  p -- P3 --> man[manual P3]
  auto -- main path of crucial flow --> e2e[one e2e]
```
*Chosen: priority picks what is automated; the pyramid picks the level; Needs: shows the cost.*

## Consequences

- Target repos get the new README and template through `pm-upgrade-project`; old cases without
  `Needs:` stay valid.
- P3 behaviors lose automated tests: a regression there is found by hand or not at all, by choice.
- Auditing existing heavy tests is left for a later story.
- Follow-up tickets come from pm-ticket-split on the qa-test-cost spec.
