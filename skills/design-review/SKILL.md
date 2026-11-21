---
name: design-review
description: Review a ticket's OpenPencil design in Plannotator - export the page's frames to PNG, put them on one review page, and collect the user's verdict and annotations. Use for /floatman:design-review [ticket-id | page name], or from design-ticket after the page is designed. Do not use for code review.
argument-hint: "[ticket-id | page name]"
---

# Design review

Target (optional, else the ticket ID from the branch name): `$ARGUMENTS`

**Input:** a page `Ticket / TICKET<NNN> <id> <slug>` in `design/<name>.op`, OpenPencil running (`op status`).
**Leaves:** a verdict - `approved` or `changes requested` with the user's feedback. Nothing is uploaded:
the PNGs stay in the scratchpad and Plannotator runs on 127.0.0.1.

## Steps

1. **Find the page.** A page name: use it. A ticket ID (given or from the branch): the page whose name
   contains it. None found, or `op status` fails: say so and stop.
2. **Export.** Make the page active, then
   `op export-frames --output-dir <scratchpad>/design-review/TICKET<NNN>/ --format png`.
   Remove PNGs from an earlier round first, so the review shows only the current frames.
   Files are named `<NN>-<frame name>.png`: rename each to `<NN>-<kebab-case>.png` (no spaces) so
   Markdown image links work. Put the active page back afterwards.
3. **Review page.** Write `<scratchpad>/design-review/TICKET<NNN>/review.md`:
   - `# TICKET<NNN> design: <title>`, then two or three lines of design notes.
   - Per frame, in canvas order: `## <frame name>`, then `![<frame name>](<file>.png)`.
4. **Review.** Run `floatman:doc-review` on `review.md`. Called from ticket-plan with new or changed
   specs: pass them in the same review, design page last.
5. **Verdict.**
   - `changes requested`: called alone, edit the page per the feedback and go to step 2.
     Called from design-ticket: return the feedback to it.
   - Never treat a closed review as approval.

End with: verdict, page reviewed, frame count, feedback list (if any).
