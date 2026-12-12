---
name: loop-design
description: Run the design workflow on a design ticket - set up the design tool if needed, pick the ticket, design its screens and have them reviewed, audit them for accessibility and edge cases, then ship the design. Use when the user asks for floatman loop-design [ticket-id | filter].
argument-hint: "[ticket-id | filter]"
disable-model-invocation: true
---

# Design loop

Ticket ID or filter (optional): `$ARGUMENTS`

Runs the floatman design skills in order. Each step's own rules apply. Every commit goes through
`floatman:commit`, run by you. Never commit to `main` or push without the user's explicit yes.

Every question, stop and summary goes to the user per [ask.md](reference/ask.md) (Plannotator
Inbox first). Started directly (not from flow): open the thread `Design: <ticket or filter>` and
write the marker file ask.md names, then run the [version check](reference/harness.md#version-check).
Any stop: send the stop report per ask.md, then delete the marker. A missing skill:
[harness.md, Missing skills](reference/harness.md#missing-skills).

## Steps

1. Tree not clean: stop and show it. Never stash or discard.
2. No `Design tool:` line in `AGENTS.md`, or `none` for a project that now has a UI:
   `design-init`, then commit it on its `chore/` branch and ask the user to merge it first.
3. Choose the ticket: `$ARGUMENTS` is a ticket ID: use it. Otherwise `pm-ticket-recommend` with
   `subset:design` and the filter. No ticket chosen: stop.
4. `pm-ticket-pick` with the ID.
5. `design-ticket` with the ID. It designs the screens and runs `design-review` until approved.
6. `design-audit` on the ticket. Picked findings go back to step 5; then audit again.
7. `design-implement` with the ID: checks the criteria against the approved screens and commits
   the design files, `product.md` and the flow files.
8. `eng-ship`: squash, fast-forward `main`, close the ticket and push, each on the user's yes.
   (design-review's approval stands in for eng-review.)
9. Summary in two lines: ticket ID and title, commit on `main`, and the engineering tickets that
   depend on it. Next: `/floatman:flow <that ticket>`.
