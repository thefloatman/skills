---
name: loop-pm
description: Run the project management workflow on an idea - grill it, write the story spec, split it into tickets, then recommend the first ticket to start. Use when the user asks for floatman loop-pm [idea].
argument-hint: "[idea]"
disable-model-invocation: true
---

# PM loop

Idea (optional): `$ARGUMENTS`

Runs the floatman project management skills in order. Each step's own rules apply. Never commit
to `main` or push without the user's explicit yes.

Every question, stop and summary goes to the user per [ask.md](reference/ask.md) (Plannotator
Inbox first). Started directly (not from flow): open the thread `PM: <idea>` and write the marker
file ask.md names, then run the [version check](reference/harness.md#version-check). Any stop: send
the stop report per ask.md, then delete the marker. A missing skill: [harness.md, Missing
skills](reference/harness.md#missing-skills).

## Steps

1. Tree not clean: stop and show it. Never stash or discard.
2. `pm-grill` on the idea (none given: ask for it). Ends with a confirmed summary.
3. On `main`: `git switch -c docs/<story>-spec`. `pm-spec` with the summary. Ends approved.
4. `pm-implement` with the story: commits the spec, the glossary and any DRs. Then ask per ask.md to
   fast-forward `main` to the branch, so every ticket branch starts from the spec. Yes:
   `git switch main`, `git merge --ff-only docs/<story>-spec`, delete the branch. Push only on
   its own yes. No: stop; the tickets need the spec on `main`.
5. `pm-ticket-split` on the spec. Ends with the tickets filed.
6. `pm-ticket-recommend` filtered to the story. Returns the ticket to start.
7. Summary in three lines: the spec, the tickets (count per subset), the recommended ticket and
   its subset. Next step: `/floatman:flow <ticket>` to build it.
