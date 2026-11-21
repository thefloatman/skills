---
name: ticket-review
description: Ticket workflow step 4 - run an agent code review, post its findings into Plannotator, have the user review the latest ticket commit there and decide whether to ship or go back to planning. Use for /floatman:ticket-review or after ticket-implement. Do not use for general code review or for diffs outside a ticket branch.
---

# Ticket review

Ticket operations (**bold** names): [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).

**Input:** ticket branch whose last commit is the latest ticket-implement round.
Only that commit's code is reviewed: earlier rounds were reviewed already.
**Leaves:** a verdict - `approved` (go to ticket-ship) or `changes requested` (go to ticket-plan).
Feedback is saved as a ticket comment. Code is not changed.

## Steps

1. Uncommitted changes (`git status --porcelain` not empty): stop, ticket-implement must commit first.
   No commits on the branch (`git rev-list --count main..HEAD` is 0): stop and say so.
2. Scope: only code. `<code>` is the code folder the repo's `AGENTS.md` names (e.g. `codebase/`);
   none named: the whole repo. Docs, specs, DRs and design files are not reviewed here: ticket-plan had them approved.
   `git show HEAD --stat -- <code>` is empty: say "No code changes in this commit; nothing to review",
   skip steps 3-7 and ask the verdict with AskUserQuestion ("Approve", "Request changes");
   Request changes goes to step 9.
3. Agent review of the last commit, code only (`git show HEAD -- <code>`). Do not change code.
   - `ponytail:ponytail-review` is in your available skills: invoke it on that diff.
   - Otherwise: invoke the `code-review` skill on it, without `--fix` or `--comment`.

   Write its findings as one annotations batch (format below) to
   `<scratchpad>/review-annotations.json`, with `author` set to the skill used.
4. Open Plannotator in the background on the code diff only. Do not use the `plannotator-review`
   skill: it blocks, so nothing can be posted while it waits. Pick a free port between 20000 and
   40000, then run with `run_in_background: true` and `timeout: 7200000`:
   `git show HEAD --format= -- <code> | PLANNOTATOR_PORT=<port> plannotator review --patch-file -`.
5. Findings exist: post them into the open session.
   `curl -s -w '%{http_code}' --retry 10 --retry-connrefused --retry-delay 1 http://localhost:<port>/api/external-annotations -H 'Content-Type: application/json' -d @<scratchpad>/review-annotations.json`
   - `201`: the Inbox message (step 6) says "N agent findings are in Plannotator; delete the ones
     you disagree with."
   - Anything else: print the findings in chat, one line each (`path:line severity: problem`), and go on.
6. Send `http://localhost:<port>/` to the Plannotator Inbox, as
   [doc-review](../doc-review/SKILL.md) step 3 does: what to review (ticket, commit), and the findings line.
7. Wait for the background review to finish and read its output. Closed without feedback (output
   "Review session closed without feedback." or empty): stop. Closing is not approval.
8. Decide:
   - Approved, no annotations or requested changes: verdict `approved`.
   - Rejected, or any annotation or requested change: verdict `changes requested`.
   - Unclear: ask with AskUserQuestion, options "Approve" and "Request changes".
9. `changes requested`: as Claude, **comment** the feedback on the ticket (write it to a scratchpad
   file first, quoted as the user gave it). Then go to ticket-plan with that feedback.
   Do not fix the code directly.

End with the verdict, the number of agent findings posted and, for `changes requested`, the
feedback list.

## Annotations batch

Batches are atomic: one invalid item rejects all. Line numbers are new-file lines.

```json
{"annotations": [
  {"source": "floatman-code-review", "author": "code-review", "type": "concern",
   "filePath": "src/app.py", "lineStart": 42, "lineEnd": 42, "text": "Off-by-one: ..."},
  {"source": "floatman-code-review", "author": "code-review", "type": "suggestion",
   "scope": "file", "filePath": "src/app.py", "text": "..."}
]}
```

- `author`: `ponytail-review` or `code-review`, whichever ran.
- `type`: `concern` for bugs, `suggestion` for cleanups.
- Finding without a line: `"scope": "file"`. Finding without a file: `"scope": "general"`.
- `filePath`: repo-relative, exactly as in the commit.
- Re-posting to the same session: first
  `curl -s -X DELETE "http://localhost:<port>/api/external-annotations?source=floatman-code-review"`.
