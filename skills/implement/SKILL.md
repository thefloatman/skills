---
name: implement
description: Build approved work into one commit - check the approved input (or show a short plan for a plain request and ask yes), build it with the caller's build rule, run the repo's checks, record evidence per acceptance criterion, then commit through floatman:commit. Use when the user asks for floatman implement [ticket-id | request], or from a skill that passes its build rule. Do not use without approved input or a short plan the user said yes to.
argument-hint: "[ticket-id | request]"
---

# Implement

Work (optional): `$ARGUMENTS`

Questions and stops: [ask.md](reference/ask.md). Harness terms (`<scratchpad>`, Floatman
folder): [harness.md](reference/harness.md).

**Input:** one of:
- a work branch and the approved input the caller names (what was approved, and by whom), plus an
  optional build rule;
- run alone with a ticket ID: the plan approved for it, `<scratchpad>/plan/TICKET<NNN>.md`;
- a plain request with no ticket.

**Leaves:** one new commit on the work branch, clean tree, checks passing (except outside-tool
checks marked `not verified`, step 3), each acceptance
criterion marked met, not met, or `not verified: <reason>` with its evidence.

## Steps

1. **Approved input.** Use what the caller names. Run alone with a ticket ID and no approved plan,
   or not on its ticket branch: stop and say the ticket must be picked and its plan approved first.
   Plain request: show a short plan (files, steps, checks) and ask yes per ask.md; No: stop,
   nothing changed. On `main`, first `git switch -c <type>/<slug>` per the repo's branch naming. Returns: the input and its criteria
   (a plain request: the plan's checks).
2. **Build** exactly the approved input, following the repo's `AGENTS.md` / `CLAUDE.md` style rules.
   - A build rule given: follow it for each criterion.
   - None: build, then check each criterion by hand and note how.
   - Single writer: you edit the files yourself; never delegate edits to a subagent.
   Returns: files changed, evidence per criterion.
3. **Gates.** Run the repo's format, lint/type check and test commands for the changed parts (see
   `AGENTS.md`, `Makefile`, `package.json`). Fix failures and run them again until all pass.
   - A check fails for a reason outside the code (an outside tool or service such as an AI CLI or
     hosted API: network, quota, rate limit, sign-in): run it once more. Still failing: build no
     setup to force it (containers, sandboxes, accounts, keys), mark its criterion
     `not verified: <reason>` and go on. Unsure whether the code is the cause: treat it as the
     code. Checks that need nothing outside must still pass.
4. **Wrong input** (missing file, wrong approach, scope change): stop. Say what is wrong and
   return that reason to the caller. Do not improvise around it.
5. **Log.** The repo has a `.logs/` session-log convention (in the floatman folder,
   [harness.md, Floatman folder](reference/harness.md#floatman-folder)): add the work's ID and a
   one-line summary.
6. **Commit** on the work branch, never on `main`.
   - Stage only the files this round changed, plus the documents the caller says were approved
     with it (never `git add -A` or `git add .`).
   - Message in a scratchpad file: title `<ticket ID or type>: <what this round did>`, max 50
     chars, and a short body.
   - Run `floatman:commit`: it adds the trailers and asks the user yes or no. Never ask the user
     to type `/floatman:commit`. `No`: stop, the changes stay staged. Tell the user the next
     steps: say what to change (Claude fixes it and asks again), or ask Claude to commit later.
7. Do not push or touch the ticket.

End with: commit hash, files changed, commands run with pass/fail, each acceptance criterion with
its evidence (test name, command output or how it was checked), and a `Manual check (optional)`
list: each `not verified` criterion with the exact command or steps to try it by hand (none: leave
the list out).
