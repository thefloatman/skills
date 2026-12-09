---
name: ticket-review
description: Ticket workflow step 5 - review the latest ticket round with two read-only reviewer subagents, fix the real findings until clean, then have the user review the round in Plannotator and decide whether to ship or go back to planning. Use when the user asks for floatman ticket-review, or after ticket-implement. Do not use for general code review or for diffs outside a ticket branch.
---

# Ticket review

Ticket operations (**bold** names): [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).
Reviewer criteria, inputs and output: [reference/criteria.md](reference/criteria.md).

**Input:** ticket branch whose last commit is the latest ticket-implement round, approved plan
`<scratchpad>/plan/TICKET<NNN>.md` (in context or on disk).
Only this round's code is reviewed: earlier rounds were reviewed already.
**Leaves:** a verdict - `approved` (go to ticket-ship) or `changes requested` (go to ticket-plan) -
plus any `<id>: review fixes` commits. Feedback is saved as a ticket comment. Diffs and findings stay
in `<scratchpad>/review/`: scratchpad only, never committed.

## Steps

1. Uncommitted changes (`git status --porcelain` not empty): stop, ticket-implement must commit first.
   No commits on the branch (`git rev-list --count main..HEAD` is 0): stop and say so.
2. Scope: only code. `<code>` is the code folder the repo's `AGENTS.md` names (e.g. `src/`);
   none named: the whole repo. Docs, specs, DRs and design files are not reviewed here: ticket-plan had them approved.
   `BASE` = `git rev-parse HEAD~1` (the commit before this round). `git diff BASE..HEAD --stat -- <code>`
   is empty: say "No code changes in this round; nothing to review", skip steps 3-8 and ask the
   verdict per [ask.md](../commit/reference/ask.md) ("Approve", "Request changes"); Request changes goes to step 10.
3. **Agent review.** Write `git diff BASE..HEAD -- <code>` to `<scratchpad>/review/round.diff`. Run
   the two reviewers (A and B) from [criteria.md](reference/criteria.md) with **delegate-read**
   ([harness.md](../commit/reference/harness.md)), on the models the criteria name. Agent type:
   `floatman:ticket-reviewer` if listed: its short tool list keeps MCP tool schemas out of its
   context. Give each reviewer its two criteria and the inputs from criteria.md. Collect the JSON findings.
4. **Filter vs. intent.** For each finding, open the code and keep it only if it is real and in scope
   of the ticket and the approved plan. Dismissed findings keep a one-line reason. A kept finding that
   needs a plan change: stop and go to ticket-plan with it.
5. **Fix** the kept findings yourself (single writer). Run the gates (ticket-implement step 3), then
   commit as ticket-implement step 6 does, title `<id>: review fixes`. Re-review only the fix
   (`git diff <HEAD before the fix>..HEAD -- <code>`) against the four criteria. Do this yourself, without
   subagents: fix diffs are small, and you already hold the findings. Spawn the reviewers again (step 3)
   only when the fix diff is over ~200 lines. Repeat until no finding is kept, at most 3 rounds. Findings
   still kept after 3 rounds go to the user unfixed.
6. **Human review.** No `plannotator` CLI: show `git diff BASE..HEAD --stat -- <code>`, the round's
   commits and the dismissed or unfixed findings, ask per [ask.md](../commit/reference/ask.md)
   ("Approve", "Request changes" with the feedback as an open answer), and go to step 9's decision.
   Otherwise open Plannotator on the whole round with **run-long**. Do not use the
   `plannotator-review` skill: it blocks, so nothing can be posted while it waits. Pick a free port
   between 20000 and 40000, then run:
   `git diff BASE..HEAD -- <code> | PLANNOTATOR_PORT=<port> plannotator review --patch-file -`.
7. Dismissed or unfixed findings exist: write them as one annotations batch (format below) to
   `<scratchpad>/review/annotations.json`, the reason or "unfixed after 3 rounds" in `text`, and post it:
   `curl -s -w '%{http_code}' --retry 10 --retry-connrefused --retry-delay 1 http://localhost:<port>/api/external-annotations -H 'Content-Type: application/json' -d @<scratchpad>/review/annotations.json`
   - Not `201`: print them in chat, one line each (`path:line severity: problem - reason`), and go on.
8. Send `http://localhost:<port>/` to the Plannotator Inbox, as [doc-review](../doc-review/SKILL.md)
   step 3 does: the ticket, the round's commits, and "N fixed, M dismissed (annotated)".
9. Wait for the background review to finish and read its output. Closed without feedback (output
   "Review session closed without feedback." or empty): stop. Closing is not approval.
   Decide:
   - Approved, no annotations or requested changes: verdict `approved`.
   - Rejected, or any annotation or requested change: verdict `changes requested`.
   - Unclear: ask per [ask.md](../commit/reference/ask.md), choices "Approve" and "Request changes".
10. `changes requested`: as Claude, **comment** the feedback on the ticket (write it to a scratchpad
    file first, quoted as the user gave it). Then go to ticket-plan with that feedback.
    Do not fix the user's feedback directly.

End with the verdict, review rounds, findings fixed and dismissed, the fix commits and, for
`changes requested`, the feedback list.

## Annotations batch

Batches are atomic: one invalid item rejects all. Line numbers are new-file lines.

```json
{"annotations": [
  {"source": "floatman-code-review", "author": "review-correctness", "type": "concern",
   "filePath": "src/app.py", "lineStart": 42, "lineEnd": 42, "text": "Off-by-one: ... Dismissed: ..."},
  {"source": "floatman-code-review", "author": "review-scope", "type": "suggestion",
   "scope": "file", "filePath": "src/app.py", "text": "..."}
]}
```

- `author`: `review-<criterion>`.
- `type`: `concern` for `high` and `medium`, `suggestion` for `low`.
- Finding without a line: `"scope": "file"`. Finding without a file: `"scope": "general"`.
- `filePath`: repo-relative, exactly as in the diff.
- Re-posting to the same session: first
  `curl -s -X DELETE "http://localhost:<port>/api/external-annotations?source=floatman-code-review"`.
