---
name: eng-implement
description: Ticket workflow step 4 - implement the approved ticket plan test first (red, green, refactor per acceptance criterion) by running floatman:implement with that build rule, so the round ends in one commit on the ticket branch with the repo's checks passing. Use when the user asks for floatman eng-implement, or right after pm-ticket-plan is approved. Do not use without an approved plan for the current ticket.
---

# Engineering implement

Questions and stops: [ask.md](reference/ask.md). Harness terms: [harness.md](reference/harness.md).

**Input:** ticket branch, plan approved by the user in this conversation.
**Leaves:** one new commit on the ticket branch, clean tree, checks passing, each acceptance criterion marked met, not met, or `not verified: <reason>`.

## Steps

1. No approved plan (in context, or `<scratchpad>/plan/TICKET<NNN>.md` that docs-review approved): stop
   and run pm-ticket-plan.
2. Run `floatman:implement` with:
   - **Approved input:** that plan, plus the docs and design pm-ticket-plan approved (staged with
     the round).
   - **Build rule:** test first. For each `pending` case ID in the plan's Tests section, in the
     style of its level's guide ([unit](reference/test-levels/unit.md),
     [integration](reference/test-levels/integration.md), [e2e](reference/test-levels/e2e.md)):
     - Red: write the test from the case's Steps and Expected, named `<case ID> <what it checks>`,
       run it, and check it fails for the expected reason (not a typo or import error).
     - Green: write the least code that makes it pass.
     - Refactor: tidy up with the tests still green.
       (Red-green loop inspired by Matt Pocock's `tdd` skill, https://github.com/mattpocock/skills, MIT.)
     - Set the case's `Automated:` in its flow file to `<test file>::<test name>`.
     A `manual` case: check it by hand and note how. The code changes what a doc's diagram shows:
     run `floatman:docs-visuals` on that doc.
   - **Commit title:** `<id>: <what this round did>`. These commits are squashed by eng-ship.
   implement missing: follow these steps yourself with the rule above
   ([harness.md, Missing skills](reference/harness.md#missing-skills)).
3. implement returns a wrong-plan reason: go back to pm-ticket-plan with it.
4. The commit is refused (`No`): stop. Next steps: say what to change, or run
   `/floatman:loop-engineering` later, which finds the ticket and resumes here.

End with implement's report: commit hash, files changed, commands run with pass/fail, each
acceptance criterion with evidence (test name or command output).
