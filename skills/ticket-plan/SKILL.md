---
name: ticket-plan
description: Ticket workflow step 3 - write an implementation plan for the current ticket and get it approved through doc-review (Plannotator when installed, else in the chat). Use when the user asks for floatman ticket-plan, after ticket-research, or when ticket-review or ticket-implement sends work back to planning. Do not use for planning that is not tied to a ticket branch.
---

# Ticket plan

Ticket operations: [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).
Harness terms (`<scratchpad>`): [harness.md](../commit/reference/harness.md).

**Input:** on a ticket branch with an `in-progress` ticket (ID is in the branch name).
Optional: review feedback or a reason the last plan failed.
**Leaves:** approved docs (specs, DRs, design) and an approved plan in
`<scratchpad>/plan/TICKET<NNN>.md`. No code changes.

## Steps

1. Get the ticket ID from the branch. Re-read the ticket and its comments if not in context.
   Read `<scratchpad>/research/TICKET<NNN>.md`; missing (new session or skipped): run
   `floatman:ticket-research` first.
2. **Docs first.** Decide which docs the ticket needs, from the repo's `AGENTS.md` (spec folder,
   DR kinds and templates). Typical: `product.md` for new behavior or UI, `tech.md` for a non-trivial
   "how", a DR for a major tech, product, design, data or security choice.
   - Ticket has the `design` label or changes UI, `product.md` has no `**Design:**` link, and the
     repo's `Design tool:` is not `none`: run `floatman:design-ticket` first.
   - Write or update the docs, run `floatman:doc-visuals` on them, then run `floatman:doc-review`
     on all new or changed docs in one review. Loop until `approved`.
   - No doc needed: say so in one line and go on.
   - Revision round: re-review only the docs that change.
3. Start from the research file; explore read-only only its gaps and open questions. Until the
   plan is approved, edit no file except the plan file `<scratchpad>/plan/TICKET<NNN>.md`.
4. Write the plan with these sections:
   - Goal (ticket ID + title)
   - Acceptance criteria. Missing or unclear: ask the user per [ask.md](../commit/reference/ask.md).
     Never guess scope.
   - Files to change
   - Approach. Open it with a "to be" Mermaid diagram of the change, drawn per
     `floatman:doc-visuals`: the files and components it touches and the flow between them. UI
     ticket: link the design page. Then link the approved docs from step 2 and the research file.
     Revision round: update the diagram when the approach changes.
   - Tests
   - Risks
   - Out of scope
   - If this is a revision: "Feedback addressed", one line per earlier comment or annotation.
5. Run `floatman:doc-review` on the plan file, on the ticket's thread.
6. `changes requested`: revise to address every annotation, then run doc-review again.
   Never resubmit an unchanged plan.
7. Approved: stop. Write no code in this skill.
