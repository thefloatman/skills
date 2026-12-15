---
name: loop-engineering
description: Run the whole ticket workflow - pick, research, plan, implement, review, ship - one ticket at a time, then offer the next. Use when the user asks for floatman loop-engineering [ticket-id | filter].
argument-hint: "[ticket-id | filter]"
disable-model-invocation: true
---

# Ticket loop

Ticket ID (optional): `$ARGUMENTS`

Runs the floatman ticket skills in order. Each step's own rules apply, including:
eng-implement commits each round on the ticket branch. Every commit goes through
`floatman:commit`, run by you: it asks the user yes or no; never ask the user to type it. Never
commit to `main`, close or push without the user's explicit yes.

Every question, stop and summary in this loop goes to the user per
[ask.md](reference/ask.md) (Plannotator Inbox first), on the loop's thread. Started
directly (not from flow): open the thread `Loop: <ticket ID or filter>` and write the marker file
ask.md names before step 1, then run the
[version check](reference/harness.md#version-check) (it never blocks). Any stop in steps 1-9, including a stop inside a step skill: send the
stop report per ask.md, then delete the marker.

## Steps

1. One ticket at a time. If the current branch is a ticket branch whose ticket has `in-progress`,
   or the tree has uncommitted changes: ask, per [ask.md](reference/ask.md), whether to
   resume that ticket (jump to the matching step)
   or stop. Never start a second ticket. Stop: tell the user what is open (branch, ticket,
   uncommitted files) and the next steps: finish or commit that work (or ask Claude to resume),
   then run `/floatman:loop-engineering` again. Resuming before implement without the research file: run
   step 4 first.
2. Choose the ticket.
   - `$ARGUMENTS` is a ticket ID: use it.
   - Otherwise (empty, or free text such as "any backend ticket"): `pm-ticket-recommend` with
     `$ARGUMENTS` as the filter. Leave out `subset:design`, `subset:qa` and `subset:docs` tickets:
     flow runs those with their own loops. No ticket chosen: stop.
3. `pm-ticket-pick` with the chosen ID.
4. `pm-ticket-research`: read-only subagents research the ticket; summary in the scratchpad.
5. `pm-ticket-plan`: specs, DRs and design approved first, then the plan (docs-review). Wait for approval.
6. `eng-implement`. Plan turns out wrong: back to step 5 with the reason.
7. `eng-review` (reviewer subagents, fixes until clean, then your verdict).
   `changes requested`: back to step 5 with the feedback.
8. `eng-ship`. User picks "Stop": end the loop here with a summary.
9. Summary in two lines: ticket ID + title, commit hash on main, plus implement's
   `Manual check (optional)` list when it has one. Then ask whether to start the next
   ticket, per [ask.md](reference/ask.md). Choices: "Clear and continue", "Continue here",
   "Stop". Recommended: "Clear and continue" - each ticket should start with fresh context.
   - "Clear and continue": send an `:::action` block per ask.md: run `/clear`, then
     `/floatman:loop-engineering`, in the terminal. End the loop. Do not start the next ticket in this
     conversation.
   - "Continue here": go to step 2 with no ticket ID.
   - "Stop": end the loop. Tell the user: when ready, run `/clear`, then `/floatman:loop-engineering`.
