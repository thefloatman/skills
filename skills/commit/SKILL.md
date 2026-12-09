---
name: commit
description: Commit staged changes with machine-parsable AI audit trailers (model, session ID, effort, tools invoked, transcript path) read from the live agent session (full set where floatman has a session reader, Claude Code so far; fewer elsewhere), plus a scrubbed transcript git note when the repo opts in, after the user answers yes (in the Plannotator Inbox when available). Use when the user asks for floatman commit, or when another floatman skill or the user asks to commit staged work.
---

# Commit

Commit the staged changes. You write only the human text; a script supplies the audit
trailers from real session data. Never type trailer values yourself.

## Steps

1. Run `git status` and `git diff --staged`.
   - Nothing staged: ask the user what to stage. Never run `git add -A` or `git add .` on your own.
2. Write the message to a file in `<scratchpad>` ([harness.md](reference/harness.md)), not the repo:
   - Title: imperative, max 50 characters.
   - Blank line, then a body: what changed and why, wrapped at 72 columns.
   - No trailers, no `Co-authored-by` line.
3. Get the trailer args (`scripts/` sits next to this SKILL.md, in the skill's base directory):
   ```bash
   python3 <skill base directory>/scripts/trailers.py
   ```
   It prints one `--trailer '...'` arg per line. Report any `warning:` lines to the user.
4. Ask yes or no before committing, per [reference/ask.md](reference/ask.md): show the message,
   the `git diff --staged --stat` and any `warning:` lines; choices `Yes` and `No`. Called from a
   skill that already got the user's yes for this exact message and staged files: skip this step.
   - `No`: the changes stay staged. Next steps: to commit later, ask Claude to commit (or run
     `/floatman:commit`); to change the message or files, say what to change; to leave a file
     out, `git restore --staged <file>`.
5. `Yes`: run the trailer script again (the tools used changed while asking), then commit,
   passing its printed args unchanged:
   ```bash
   git commit -F <msgfile> --trailer '...' --trailer '...'
   ```
   Let pre-commit hooks run. Never use `--no-verify`. If a hook fails, fix the cause,
   re-stage, and commit again (new commit, not `--amend`).
6. The repo's root `AGENTS.md` has an `## AI Session Logs` section: store the session transcript
   as a git note on the new commit:
   ```bash
   python3 <skill base directory>/scripts/ai_log_note.py HEAD
   ```
   It trims and scrubs the transcript (no PII, no absolute paths) and never fails the commit.
   Report any `warning:` lines to the user.
7. Run `git log -1 --format=%B` and end your reply with that exact output in this fence:

   ````
   ```git-commit-block
   <message>
   ```
   ````
