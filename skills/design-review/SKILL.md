---
name: design-review
description: Review UI mockups visually - serve the repo's design/ folder on a local web server, open the mockup pages in the browser, and collect the user's verdict. Use for /floatman:design-review [ticket-id | mockup folder], or from design-ticket after mockups are written. Do not use for code review, and never use Plannotator for it.
argument-hint: "[ticket-id | mockup folder]"
---

# Design review

Target (optional, else the ticket ID from the branch name): `$ARGUMENTS`

**Input:** mockups under `design/mockups/<id>-<slug>/` (static HTML linking `design/tokens.css`).
**Leaves:** a verdict - `approved` or `changes requested` with the user's feedback - and the server stopped.
Nothing is uploaded; the server listens on 127.0.0.1 only.

## Steps

1. **Find the mockups.** A path: use it. A ticket ID (given or from the branch): `design/mockups/<id>-*/`.
   None found: say so and stop. Show the page list (`index.html` first).
2. **Serve.** Pick a free port between 20000 and 40000. Start, in the background
   (`run_in_background: true`, `timeout: 7200000`):
   `python3 design/serve.py --port <port>` (or, without `design/serve.py`,
   `python3 -m http.server <port> --bind 127.0.0.1 -d design`).
   Serve `design/`, not the mockup folder: pages link `../../tokens.css` and the fonts.
   Wait until `http://127.0.0.1:<port>/` answers. Its start page (`design/index.html`) has three pages: the brand overview, `?page=components`, and `?page=screens` (UI kits and every mockup).
3. **Open.** `open http://127.0.0.1:<port>/mockups/<folder>/` (macOS; `xdg-open` on Linux). Tell the
   user the URL in one line, and that the page reloads the files live.
4. **Verdict.** AskUserQuestion: "Approve", "Request changes", "Stop review".
   - Request changes: get the feedback (the "Other" text or a follow-up question), quoted as given.
     Called alone: apply it to the same files, tell the user to reload, and ask again.
     Called from design-ticket: return the feedback to it.
   - Never treat silence or a closed browser tab as approval.
5. **Stop the server** (TaskStop on its task) after "Approve" or "Stop review", also after an error.

End with: verdict, URL reviewed, feedback list (if any).
