---
name: qa-test-cases
description: Write and update test cases in the repo's test repository (docs/qa/, one folder per feature, one file per user flow) - from a ticket's acceptance criteria and specs, or from a feature's existing code - with stable case IDs, a test level (unit, integration, e2e) and automated or manual, then have them approved. Use when the user asks for floatman qa-test-cases [ticket-id | feature], from pm-ticket-plan, or from loop-qa. Do not use to write test code (qa-test-build).
argument-hint: "[ticket-id | feature]"
---

# QA test cases

Target (optional, else the ticket in the branch name): `$ARGUMENTS`

Ticket operations (**bold** names): [project files](reference/harness.md#project-files).
Harness capabilities (**bold**): [harness.md](reference/harness.md).
Questions and stops: [ask.md](reference/ask.md).
`docs/` sits under the repo's floatman folder: [harness.md, Floatman folder](reference/harness.md#floatman-folder).
Repository rules and case format: `docs/qa/README.md` and `docs/qa/TEMPLATE-flow.md`
(from [qa/ templates](reference/qa/)).

**Input:** a ticket ID (its acceptance criteria and spec folder), or a feature name for code that
has no cases yet.
**Leaves:** approved flow files and index in `docs/qa/`, and the list of case IDs it added,
changed or deprecated. No test code, no commit: pm-ticket-plan's docs go in with eng-implement's
commit, loop-qa commits its own.

## Steps

1. **Read.**
   - No `docs/qa/README.md`: copy both templates from
     [qa/ templates](reference/qa/) into `docs/qa/` (never overwrite).
   - Read the index, the flow files of the features in scope, and the accepted QDRs in `docs/DR/`
     (test strategy: which levels exist, what must be automated). Name cases with the
     terms in `docs/GLOSSARY.md`.
   - Ticket: the ticket and its comments (**show**), acceptance criteria, `product.md`, `tech.md`.
   - Feature: **delegate-read** one `sonnet` subagent: "List the user flows of `<feature>`: entry
     point, steps, outcomes, error paths, with `file:line`. Read only; facts, no advice."
   - Returns: the flows in scope and their current cases.
2. **Map.** Place each behavior in a feature and flow. A flow that fits no existing file gets a new
   one from `TEMPLATE-flow.md`; a new feature gets a folder and a `<KEY>` (short, uppercase, unique).
   Returns: the flow files to add or edit.
3. **Write cases.**
   - Each acceptance criterion or behavior: at least one case, with its edge cases the spec or code
     implies (empty, invalid, no permission, limits). Never invent behavior the spec does not have.
   - Priority first, per the README's test pyramid: P1 crucial, P2 important, P3 nice to check.
   - Level: the lowest layer that proves it. e2e only for a crucial flow's main path, at most one
     per flow. P2 is never e2e: move it to unit or integration.
   - New case: next ID, `Automated: pending`; P3: `manual (P3)`; `manual (<why>)` when no test
     can check it. Each new automated case gets `Needs:`: what its test needs to run (`none` for
     unit). Weigh it: a cheaper level that still proves the case wins.
   - Changed behavior: edit the case in place, add the ticket to `Tickets:`; a built test that no
     longer matches: set `Automated: pending` and keep the old path in a note.
   - Removed behavior: `Status: deprecated (TICKET<NNN>: <why>)`. Never delete or renumber.
   - New flow file: draw its flow diagram per `floatman:docs-visuals`.
   - Update the index row of each feature touched.
   Returns: case IDs with `added`, `changed` or `deprecated`.
4. **Approve.** Called from pm-ticket-plan: return the files, its docs-review covers them. Otherwise
   run `floatman:docs-review` on the changed files. `changes requested`: revise, review again.

End with: files changed, and each case ID with its change, level and `Automated:` value.
