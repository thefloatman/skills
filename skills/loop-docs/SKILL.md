---
name: loop-docs
description: Run the docs workflow on a docs ticket or a doc request - write or update the document, add its diagrams, have it reviewed, then commit and ship it. Use when the user asks for floatman loop-docs [ticket-id | kind and topic].
argument-hint: "[ticket-id | kind and topic]"
disable-model-invocation: true
---

# Docs loop

Ticket ID or request (optional): `$ARGUMENTS`

Runs the floatman docs skills in order. Each step's own rules apply. Every commit goes through
`floatman:commit`, run by you. Never commit to `main` or push without the user's explicit yes.

Every question, stop and summary goes to the user per [ask.md](reference/ask.md) (Plannotator
Inbox first). Started directly (not from flow): open the thread `Docs: <ticket or request>` and
write the marker file ask.md names, then run the [version check](reference/harness.md#version-check).
Any stop: send the stop report per ask.md, then delete the marker. A missing skill:
[harness.md, Missing skills](reference/harness.md#missing-skills).

## Steps

1. Tree not clean: stop and show it. Never stash or discard.
2. Choose the work: a ticket ID: use it (`pm-ticket-pick` with it). A request: on `main`,
   `git switch -c docs/<slug>`. Empty: `pm-ticket-recommend` with `subset:docs`; no ticket: stop.
3. `docs-write` with the ticket's or the request's kind and topic.
4. `docs-visuals` on the document when it explains a flow, a structure or a decision.
5. `docs-review` on the files. `changes requested`: back to step 3 with the feedback.
6. `docs-implement` with the ticket or the request: checks it against the approved files and
   commits them.
7. Ticket: `eng-ship` (docs-review's approval stands in for eng-review). Request: next steps are
   to merge the `docs/` branch (fast-forward or a pull request).
8. Summary in two lines: the document, the commit, and what is left.
