---
name: design-review
description: Review a ticket's design with the user - export it with the repo's design tool (PNG frames from OpenPencil, Figma or Penpot, or HTML mockups as they are), put it on one review page, and collect the user's verdict and annotations. Use when the user asks for floatman design-review [ticket-id | page name], or from design-ticket after the design is made. Do not use for code review.
argument-hint: "[ticket-id | page name]"
---

# Design review

Target (optional, else the ticket ID from the branch name): `$ARGUMENTS`

Design tool and its operations (**bold** names): [../design-init/reference/design-tools.md](../design-init/reference/design-tools.md).
Questions and stops: [ask.md](../commit/reference/ask.md).
`design/` sits under the repo's floatman folder: [tickets.md, Floatman folder](../pm-ticket-pick/reference/tickets.md#floatman-folder).

**Input:** a ticket's design made by design-ticket, and the design tool's **ready** passing.
**Leaves:** a verdict - `approved` or `changes requested` with the user's feedback. Nothing is
uploaded: exports stay in the scratchpad.

## Steps

1. **Find the design.** A page name: use it. A ticket ID (given or from the branch): the ticket's
   design per the driver (page, folder or section that contains it). None found, or **ready**
   fails: say so and stop.
2. **Export.** Run **export**. `<dir>` is `<scratchpad>/design-review/TICKET<NNN>`; this skill's
   folder is `<design-review-dir>`.
3. **Review page.** PNGs: write `<dir>/review.md`:
   - `# TICKET<NNN> design: <title>`, then two or three lines of design notes.
   - Per frame, in canvas order: `## <frame name>`, then `![<frame name>](<file>.png)`.

   Files reviewed as they are (HTML): they are the review, in flow order. Nothing exported
   (review only in the tool): skip to step 5.
4. **Review.** Run `floatman:docs-review` on `review.md` or the files. Called from pm-ticket-plan with
   new or changed specs: pass them in the same review, design last.
5. **Review in the tool** (no export only): send the design link and the frame list, then ask per
   [ask.md](../commit/reference/ask.md): `Approved` / `Changes requested` (open answer for the
   feedback; comments in the tool count, read them if the MCP tools can).
6. **Verdict.**
   - `changes requested`: called alone, change the design per the feedback and go to step 2.
     Called from design-ticket: return the feedback to it.
   - Never treat a closed review as approval.

End with: verdict, design reviewed, screen count, feedback list (if any).
