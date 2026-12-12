# ADR002: One shared implement skill, domain build rules on top

**Status:** Accepted
**Date:** December 12, 2026
**Authors:** thefloatman
**Impacted Domain / Area:** skills
**Related:** TICKET001 (d1bcc30), ADR001

---

## Context

`eng-implement` holds the whole "build an approved plan" contract: plan check, test-first build,
gates, evidence per acceptance criterion, one commit. The design, docs, qa and pm loops have no
such step. Each one stages and commits its own way, and `qa-test-build` commits by itself. None of
them reuse the engineering contract, because it is written for code only.

```mermaid
flowchart LR
  LE[loop-engineering] --> EI[eng-implement: plan, TDD, gates, commit]
  LD[loop-design] --> CD[stage + commit]
  LDo[loop-docs] --> CDo[stage + commit]
  LQ[loop-qa] --> QB[qa-test-build: build + commit]
  LP[loop-pm] --> CP[stage + commit]
```
*Only engineering has the build contract. Each other loop commits its own way.*

## Options

### Option A: Rename eng-implement to implement and add domain branches inside it
- Pros: one skill, one place to read.
- Cons: `implement` names every domain, so a new domain means editing it. That is the same
  coupling as today.

### Option B: Plain implement, called by domain implement skills that pass a build rule
- Pros: `implement` never names a domain. Each domain keeps its rules (TDD, test levels) in its own
  skill, and loops keep calling a skill with their prefix.
- Cons: six skills instead of one. Each domain skill installed alone needs a fallback when
  `implement` is missing.

### Option C: Loops call implement, and implement picks the domain skill by subset
- Pros: loops have a single entry point.
- Cons: `implement` needs a subset table, which brings back Option A's coupling.

## Outcome

Option B. `implement` owns the contract: plan check (or a short plan and a yes for a plain
request), build, gates, evidence, commit. `eng-`, `design-`, `qa-`, `docs-` and `pm-implement` run
it by name with their **Build rule**. No alias is kept for the old `eng-implement` behaviour,
because `eng-implement` stays as the engineering domain skill.

```mermaid
flowchart LR
  LE[loop-engineering] --> EI[eng-implement] --> I[implement]
  LD[loop-design] --> DI[design-implement] --> I
  LDo[loop-docs] --> DoI[docs-implement] --> I
  LQ[loop-qa] --> QI[qa-implement] --> I
  LP[loop-pm] --> PI[pm-implement] --> I
  I --> C[floatman:commit]
```
*Every loop reaches one contract through its domain skill.*

## Consequences

- Technical: `eng-review` cites `implement`'s steps instead of `eng-implement`'s.
  `qa-test-build` skips its own commit inside `qa-implement`. `shared/harness.md` gets a
  Missing-skills fallback for `implement`.
- Product: users still type the same loop commands. `implement` can also be run alone with a plain
  request.
- Follow-up: none planned.
