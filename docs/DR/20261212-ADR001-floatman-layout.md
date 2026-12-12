# ADR001: Floatman folders at the repo root

**Status:** Accepted
**Date:** December 12, 2026
**Authors:** thefloatman
**Impacted Domain / Area:** skills
**Related:** none

---

## Context

floatman-skills now uses its own workflow: tickets, specs, decision records and test cases. The
floatman skills need one place for those files (`docs/`, `design/`, `.logs/`). The repo has no
root `docs/` or `design/` yet, so nothing clashes.

```mermaid
flowchart LR
  R[repo root] --> S[skills/ shared/ hooks/ scripts/ agents/]
  R --> X[no docs/ or design/ yet]
```
*The plugin code sits at the root; there is no project docs folder yet.*

## Options

### Option A: Repo root
- Pros: shortest paths; `docs/` is where readers look first; no clash today.
- Cons: a future docs site would have to share `docs/`.

### Option B: `floatman/`
- Pros: one visible folder, never clashes with a docs site.
- Cons: longer paths; reads as part of the plugin's own code in this repo.

### Option C: `.floatman/`
- Pros: hidden, out of the way.
- Cons: easy to miss; editors and file browsers hide it.

## Outcome

Option A: `docs/`, `design/` and `.logs/` live at the repo root. `AGENTS.md` records it as
`Floatman folder: .`. Code layout stays the project's own choice: floatman never moves or
creates code folders.

```mermaid
flowchart LR
  R[repo root] --> S[skills/ shared/ hooks/ scripts/ agents/]
  R --> D[docs/ design/ .logs/]
  A[AGENTS.md] -. Floatman folder: . .-> D
```
*Plugin code and floatman project files side by side at the root.*

## Consequences

- Skills resolve `docs/`, `design/` and `.logs/` at the root of this repo.
- A future docs site needs its own folder, or a move to `floatman/` with
  `/floatman:pm-upgrade-project`.
- `.logs/` is gitignored.
