---
name: idea
description: Capture an idea to come back to later - grill it, write its requirements as a story spec, and file exactly one story ticket that links the spec. No design, no implementation, no ticket splitting. Use when the user asks for floatman idea [idea].
argument-hint: "[idea]"
disable-model-invocation: true
---

# Idea

Idea (optional): `$ARGUMENTS`

Parks an idea as a spec and one ticket, so you can come back later and check whether it still
holds. Each step's own rules apply. Never commit to `main` or push without the user's explicit yes.

Every question, stop and summary goes to the user per [ask.md](reference/ask.md) (Plannotator
Inbox first). Started directly (not from flow): open the thread `Idea: <short idea>`, write that
name to the marker file ask.md names before the first message, then run the
[version check](reference/harness.md#version-check). From flow: reuse its thread and marker.
Any stop: send the stop report per ask.md, then delete the marker. Ticket operations (**bold**):
[project files](reference/harness.md#project-files). A missing skill:
[harness.md, Missing skills](reference/harness.md#missing-skills).

**Input:** an idea, in a repo set up by `pm-init-project`.
**Leaves:** an approved `docs/specs/<story>/product.md` committed on `main` (if the user says yes),
and one open story ticket linking it. No design, no code, no other tickets.

## Steps

1. Tree not clean: stop and show it. Never stash or discard.
2. `pm-grill` on the idea (none given: ask for it). Ends with a confirmed summary.
3. On `main`: `git switch -c docs/<story>-idea`. `pm-spec` with the summary. Ends approved.
4. Stage the spec, the glossary and any DRs; run `floatman:commit`. Then ask per ask.md to
   fast-forward `main` to the branch. Yes: `git switch main`, `git merge --ff-only
   docs/<story>-idea`, delete the branch. Push only on its own yes. No: leave the branch and say so.
5. `pm-ticket-creation` with the spec. Exactly one ticket for the whole story:
   - Story and criteria come from the spec's goal and acceptance outline; ask only what is missing.
   - `story:` is the spec's story, `subset:` the one most of the work falls in.
   - Technical notes: `Spec: docs/specs/<story>/product.md` and `Captured: <YYYY-MM-DD>`.
   - INVEST says it is too big: keep it as one; note "Split with pm-ticket-split when picked up".
   Returns the ticket ID.
6. Summary in three lines: the spec, the ticket, and the next step for later: reread the spec;
   still valid: `floatman:pm-ticket-split` on it (or `/floatman:flow <ticket>` if it is one
   ticket's worth); no longer valid: **close** the ticket. Delete the marker.
