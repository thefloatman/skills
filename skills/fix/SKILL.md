---
name: fix
description: Fix a small thing fast - reproduce it, fix the root cause with the smallest change that keeps today's behaviour, run the checks, then one human gate at the end - the user reviews the diff with a short summary (and a diagram when the context needs one), then it is committed to main. No research, no plan, no agent review, no ticket. Use when the user asks for floatman fix [problem].
argument-hint: "[problem]"
disable-model-invocation: true
---

# Fix

Problem (optional): `$ARGUMENTS`

Makes a broken thing work again without changing how the rest behaves. No research subagents, no
plan, no reviewers, no ticket: the user's review of the result is the only gate.

Every question, stop and summary goes to the user per [ask.md](reference/ask.md) (Plannotator
Inbox first). Started directly (not from flow): open the thread `Fix: <short problem>`, write
that name to the marker file ask.md names before the first message, then run the
[version check](reference/harness.md#version-check). From flow: reuse its thread and marker.
Any stop: send the stop report per ask.md, then delete the marker. A missing skill:
[harness.md, Missing skills](reference/harness.md#missing-skills).

**Input:** a problem (error, failing test, wrong output), in a git repo.
**Leaves:** on approval, one fix commit on `main` (fast-forwarded, no merge commit) and the
`fix/<slug>` branch deleted. Summary in `<scratchpad>/fix/`, never committed.

**Too big for fix.** Stop and offer `/floatman:flow <problem>` when the fix needs any of: a new
dependency, a schema or data migration, a change to a public API or a screen beyond the broken
part, a choice between designs, or more than a few files. Fix keeps today's behaviour everywhere
except the bug.

## Steps

1. Tree not clean: stop and show it. Never stash or discard. No problem given: ask for it.
2. `git switch main && git pull --ff-only` (skip the pull with no remote), then
   `git switch -c fix/<slug>`.
3. **Reproduce.** Run the failing command or test. None exists and the repo has tests: write the
   smallest test that fails for this bug. Cannot reproduce: ask the user once for steps.
   Returns: the failing command and its output.
4. **Root cause.** Read the code yourself, no subagents. Find where it breaks, as `file:line`, and
   why. Check it against **Too big for fix**. Returns: the cause in one or two lines.
5. **Fix** at the root cause, the smallest change that makes step 3 pass. No refactor, no
   cleanup beside it. Run the repo's checks for the changed components (`AGENTS.md` names them).
   Still failing after 3 tries: stop and show the output.
6. **Summary.** Write `<scratchpad>/fix/summary.md`: what broke, the cause (`file:line`), what
   changed and why it keeps the rest as it was, the checks run with their result. The cause
   spans more than one component or a flow: add a Mermaid diagram and run `floatman:docs-visuals`
   on the file. Returns the summary.
7. **Gate.** Stage the files the fix changed (never `git add -A` or `git add .`), write
   `git diff --cached main` to `<scratchpad>/fix/fix.diff`. With the `plannotator` CLI: pick a
   free port between 20000 and 40000 and run, with **run-long**,
   `PLANNOTATOR_PORT=<port> plannotator review --patch-file <scratchpad>/fix/fix.diff`.
   No CLI: show the diff stat in the chat. Send the summary (diagram in place), the diff stat and
   the review link per ask.md, with one question: `Approve`, `Change`, `Drop`.
   Recommended: `Approve`. Annotations in the review count as `Change`.
8. **Act** on the answer.
   - `Approve`: it is the yes for `floatman:commit` (title at most 50 characters, body from the
     summary). Then `git switch main`, `git merge --ff-only fix/<slug>`, run the checks,
     `git branch -d fix/<slug>`. Push only on its own yes.
   - `Change`: apply the feedback (still within **Too big for fix**), back to step 5.
   - `Drop`: leave the branch and its staged changes as they are; say so.
9. Delete the marker. End with: the cause in one line and the commit on `main`.
