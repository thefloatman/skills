---
name: design-implement
description: Commit a ticket's approved design - check each acceptance criterion against the screens design-review approved, then run floatman:implement to stage the design files, product.md and the flow files and commit them on the ticket branch. Use when the user asks for floatman design-implement [ticket-id], or from loop-design after design-audit. Do not use before design-review approves the screens.
---

# Design implement

Questions and stops: [ask.md](reference/ask.md). Harness terms: [harness.md](reference/harness.md).

**Input:** ticket branch, screens approved by design-review (design-ticket's verdict in this
conversation), design-audit findings fixed or dismissed.
**Leaves:** one new commit on the ticket branch with the design files, `product.md` and the flow
files; each acceptance criterion marked met or not met.

## Steps

1. No design-review approval for this ticket: stop and run `design-ticket`.
2. Run `floatman:implement` with:
   - **Approved input:** the approved screens, plus `product.md` and the flow files design-ticket
     changed.
   - **Build rule:** nothing to build; the screens are done. Check each acceptance criterion
     against the approved screens and name the screen that shows it. A criterion no screen shows is
     wrong input: implement stops before it commits.
   - **Commit title:** `<id>: design <what>`.
   implement missing: stage those files and run `floatman:commit` yourself (it asks yes or no)
   ([harness.md, Missing skills](reference/harness.md#missing-skills)).
3. implement returns a wrong-input reason (a criterion no screen shows): go back to `design-ticket`
   with it.

End with implement's report: commit hash, files, each criterion with its screen.
