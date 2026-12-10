---
name: docs-review
description: Have the user review docs in Plannotator, or in the chat without it - specs, decision records, ticket plans, design review pages - and get an approved or changes-requested verdict with their annotations. Use when the user asks for floatman docs-review [files...], or from pm-ticket-plan and design-review. Do not use for code (eng-review).
argument-hint: "[files...]"
---

# Doc review

Files (optional, else the docs this conversation wrote or changed): `$ARGUMENTS`

**Input:** one or more `.md` or `.html` files, e.g. `product.md`, `tech.md`, a DR, a ticket plan, a design review page.
Harness capabilities (**bold**): [harness.md](../commit/reference/harness.md).
**Leaves:** a verdict - `approved` or `changes requested` with the user's feedback - and the files
revised until approved. With Plannotator, the review is the approval: never ask it again.

## Steps

1. **Files.** None given and none written in this conversation: ask which files, or stop.
   Order them as the user should read them: product spec, tech spec, DRs, design page.
   A spec or DR with no ```` ```mermaid ```` block and no line saying why none fits: run
   `floatman:docs-visuals` on it first.
2. **Open** all files as one review with one decision:
   - No `plannotator` tool and no `plannotator` CLI (`command -v plannotator`): list the files in
     reading order (a plan: its text in the chat), then ask per [ask.md](../commit/reference/ask.md):
     `Approved` / `Changes requested`, the feedback as an open answer. Go to step 4.
   - The `plannotator` tool is available: call it with `action: "annotate"`, `target: [<files>]`,
     `gate: true`. It returns at once with a session id (`pn-...`). Send the link (step 3), then
     end your turn and wait: the decision arrives as a message naming that id.
   - Otherwise run with **run-long**:
     `plannotator annotate <file1> <file2> ... --gate --json --title "<TICKET<NNN>> docs"`.
     Send the link (step 3), then wait for it to finish and read the JSON record (`approved`,
     `feedback`, `annotations`).
3. **Send the link** to the Plannotator Inbox, since no browser tab may open. The URL: the entry
   in `plannotator sessions --json` with that `reviewId` (tool) or `target` (CLI), else the
   `Plannotator session ready: <url>` line the CLI prints. With the `plannotator_inbox` tool,
   `send_message`: what to review, the files in reading order, and the URL. One thread per
   ticket: on later rounds `reply_to` that thread. No Inbox tool, or the Inbox is off: give the
   URL in the chat instead. Also **open-browser** on the URL, so the review shows beside the chat.
4. **Decide:**
   - Approved with no notes: verdict `approved`.
   - Approved with notes: apply the notes, verdict `approved`. Notes that change scope: open the
     review again.
   - Annotations or feedback without approval: verdict `changes requested`. Revise the files to
     address every annotation, then go to step 2. Never reopen unchanged files.
   - Closed without a decision or empty output: stop and say so. Closing is not approval.
5. Called from another skill: return the verdict to it.

End with: verdict, files reviewed, rounds, and the feedback list (quoted as given).
