---
name: qa-implement
description: Automate and commit approved test cases - run qa-test-build per chosen level without its own commit, then run floatman:implement to run the checks, record each case's evidence and commit the tests, flow files and index in one commit. Use when the user asks for floatman qa-implement [levels] [ticket-id | feature], or from loop-qa. Do not use before qa-test-cases approves the cases.
argument-hint: "[unit | integration | e2e] [ticket-id | feature]"
---

# QA implement

Levels and target (optional): `$ARGUMENTS`

Questions and stops: [ask.md](reference/ask.md). Harness terms: [harness.md](reference/harness.md).

**Input:** a ticket or `test/` branch, cases approved by qa-test-cases, the levels to build now
(none: commit the cases alone).
**Leaves:** one new commit with the tests (if any), the flow files and the index; each case
automated, still `pending`, or listed as a bug.

## Steps

1. No approved cases for the target: stop and run `qa-test-cases`.
2. Run `floatman:implement` with:
   - **Approved input:** the approved cases and the chosen levels.
   - **Build rule:** `floatman:qa-test-build` per level, lowest first, with the target's `pending`
     cases, told "called from qa-implement": it skips its own commit. No levels: nothing to build.
     Evidence per case: its test name, or "not built" with the reason.
   - **Commit title:** `test: <feature> <levels> cases`, body with the case IDs.
   implement missing: run qa-test-build without that note; it commits itself
   ([harness.md, Missing skills](reference/harness.md#missing-skills)).
3. Bugs qa-test-build lists: pass them on in the report, never fix them here.

End with implement's report: commit hash, cases automated per level, cases left `pending` or
`manual`, bugs found.
