---
name: quick-flow
description: Take one small request to a commit on main in a few visible steps - a branch, a short plan the user approves, the build and checks, then the diff for Approve, Change or Drop. No ticket, no subagents, no research or spec. Use when the user asks for floatman quick-flow [request].
argument-hint: "[request]"
disable-model-invocation: true
---

# Quick flow

Request (optional): `$ARGUMENTS`

One small request, two gates (the plan, the diff), one commit on `main`. Reads no other skill but
`implement` and `floatman:commit`.

Questions and stops go to the user per [ask.md](reference/ask.md) (the Inbox when available, else
the chat). Open the thread `Quick: <short request>` and write its name to the marker file ask.md
names. Any stop: send the stop report per ask.md, then delete the marker. Terms such as
`<scratchpad>`: [harness.md](reference/harness.md).

**Too big:** several components, a spec, a design, a new dependency or a migration. Stop before
the plan and suggest `/floatman:flow <request>`.

## Steps

1. Tree not clean: stop and show `git status`. Never stash or discard. No request: ask for it.
   Too big: stop.
2. `git switch main && git pull --ff-only` (skip the pull with no remote), then
   `git switch -c quick/<slug>`.
3. Run `implement` steps 1-5 with the request as a plain request, never its commit: it shows a short
   plan (files, checks) and asks yes, builds, and runs the repo's checks. No: `git switch main`,
   `git branch -D quick/<slug>`, stop. Returns: files changed, checks with their result.
4. **Gate.** Stage the changed files (never `git add -A`), write `git diff --cached main` to
   `<scratchpad>/quick/quick.diff`. With the `plannotator` CLI, open a review of it
   (`plannotator review --patch-file <file>`, with **run-long**); otherwise show
   `git diff --cached --stat main`. Send a three-line summary (what changed, checks, result) and
   ask `Approve`, `Change`, `Drop`. Recommended: `Approve`. Annotations count as `Change`.
5. **Act.**
   - `Approve`: it is the yes for `floatman:commit` (title at most 50 characters, the request in
     the body). Then `git switch main`, `git merge --ff-only quick/<slug>`,
     `git branch -d quick/<slug>`. Push only on its own yes.
   - `Change`: apply the note, run the checks, back to step 4.
   - `Drop`: leave the branch and its staged changes as they are; say so.
   - A git step fails or the commit gets No: stop and show it, keep the branch.
6. Delete the marker. End with the commit on `main`.
