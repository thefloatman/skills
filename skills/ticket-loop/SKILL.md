---
name: ticket-loop
description: Run the whole git-bug ticket workflow - pick, plan, implement, review, ship - one ticket at a time, then offer the next. Use for /floatman:ticket-loop [ticket-id].
argument-hint: "[ticket-id]"
disable-model-invocation: true
---

# Ticket loop

Ticket ID (optional): `$ARGUMENTS`

Runs the floatman ticket skills in order. Each step's own rules apply, including:
never commit, merge, close or push without the user's explicit yes.

## Steps

1. One ticket at a time. If the current branch is a ticket branch whose ticket has `in-progress`,
   or the tree has uncommitted changes: ask whether to resume that ticket (jump to the matching step)
   or stop. Never start a second ticket.
2. `ticket-pick` with `$ARGUMENTS`.
3. `ticket-plan`. Wait for approval.
4. `ticket-implement`. Plan turns out wrong: back to step 3 with the reason.
5. `ticket-review`. `changes requested`: back to step 3 with the feedback.
6. `ticket-ship`. User picks "Stop" or "Commit on branch": end the loop here with a summary.
7. Summary in two lines: ticket ID + title, commit hash on main. Ask with AskUserQuestion whether to pick up
   the next ticket. If the conversation is long, suggest `/clear` first, then `/floatman:ticket-loop`.
   Yes without `/clear`: go to step 2 with no ticket ID.
