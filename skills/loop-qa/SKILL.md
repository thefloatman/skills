---
name: loop-qa
description: Run the QA workflow on a ticket or a feature - write or update its test cases in the test repository (docs/qa/), have them approved, then automate the chosen levels (unit, integration, e2e) and commit on a test branch. Use when the user asks for floatman loop-qa [ticket-id | feature].
argument-hint: "[ticket-id | feature]"
disable-model-invocation: true
---

# QA loop

Target (optional): `$ARGUMENTS`

Runs the floatman QA skills in order. Each step's own rules apply. Every commit goes through
`floatman:commit`, run by you. Never commit to `main` or push without the user's explicit yes.

Every question, stop and summary goes to the user per [ask.md](../commit/reference/ask.md)
(Plannotator Inbox first). Started directly (not from flow): open the thread `QA: <target>` and
write the marker file ask.md names, then run the
[version check](../commit/reference/harness.md#version-check). Any stop: send the stop report per
ask.md, then delete the marker.

## Steps

1. Tree not clean: stop and show it. Never stash or discard.
2. Choose the target.
   - `$ARGUMENTS` is a ticket ID (**show** finds it, see
     [../pm-ticket-pick/reference/tickets.md](../pm-ticket-pick/reference/tickets.md)) or a feature
     in `docs/qa/README.md`: use it.
   - Empty: show each feature with its `pending` and `manual` counts, and code areas with no
     feature yet. Ask which one per ask.md; `Recommended:` the feature with the most `pending` P1
     cases. No pick: stop.
3. Branch. Ticket: `pm-ticket-pick` with the ID (marks it `in-progress`, branches from `main`).
   Feature: on `main`, `git switch -c test/<feature>-<slug>`.
4. `qa-test-cases` with the target. It ends approved.
5. Ask which levels to build now (several allowed), each with its count of `pending` cases.
   None: commit the approved cases alone (stage `docs/qa/` files only, `floatman:commit`), go to 7.
6. `qa-test-build` per chosen level, lowest first, with the target's `pending` cases.
7. Ticket: `eng-review` on the round (the tests are code; the approved cases stand in for the
   plan). `changes requested`: back to step 4 with the feedback. Approved: `eng-ship`, which
   squashes, closes the ticket and pushes, each on the user's yes.
8. Summary in three lines: cases added or changed, cases automated per level, bugs found (and the
   tickets created for them). Feature: next step is to merge the `test/` branch into `main`
   (fast-forward or a pull request). Cases still `pending` wait for the next `/floatman:loop-qa`.
