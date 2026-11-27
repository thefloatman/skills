---
name: init-project
description: Set up a repo, new or existing, for the floatman workflow - codebase/ layout, AGENTS.md rules, docs/DR and docs/specs templates, the ticket platform (git-bug or Jira), session logs and the design/ folder. Use for /floatman:init-project [components].
argument-hint: "[components]"
disable-model-invocation: true
---

# Init project

Components (optional, comma-separated): `$ARGUMENTS`

Templates: [templates/](templates/). Moving code: [reference/migrate.md](reference/migrate.md).
Ticket platforms and their adapters: [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).

**Input:** a git repo, new or existing.
**Leaves:** branch `chore/init-project` with this layout, all changes staged, nothing committed:

```
AGENTS.md              workflow rules
docs/DR/  docs/specs/  decision records and specs
design/                brand guide, tokens, components (UI projects only)
scripts/gb             worktree-safe git-bug wrapper (git-bug only)
codebase/<component>/  backend, cli, frontend, ... each with its own AGENTS.md
.logs/                 session logs, gitignored
```

Workflow folders live at the root; code lives only under `codebase/`.

## Steps

1. **Preflight.** Yes/no questions in this skill follow [ask.md](../commit/reference/ask.md).
   - Not a git repo: ask yes or no to run `git init`. No: stop. Tell the user to run `git init`
     (or open the repo's root folder), then `/floatman:init-project` again.
   - Tree not clean (`git status --porcelain`): stop and show it. Never stash or discard.
   - Not on `main`: ask yes or no to start from the current branch. No: stop. Tell the user to
     run `git switch main`, then `/floatman:init-project` again.
   - `git switch -c chore/init-project`. Never commit on `main`.
2. **Detect mode.**
   - Existing: a root folder holds a build manifest (`pyproject.toml`, `package.json`, `go.mod`,
     `pubspec.yaml`, `Cargo.toml`, `pom.xml`, `*.csproj`), or the root itself does.
   - Otherwise new.
   - Already has `codebase/`: treat those folders as components, move nothing.
   - Read any existing `AGENTS.md` / `CLAUDE.md`. Their rules stay.
3. **Ask** with AskUserQuestion:
   - Components. Default: `$ARGUMENTS`, else the detected folders, else `backend, cli, frontend`.
   - Initial `story:` labels (epics). Free text through "Other".
   - Ticket platform: `git-bug` (default) or `jira`. An existing `Ticket platform:` line in
     `AGENTS.md` is the default.
   - Does the project have a UI? Yes: step 8 runs design-init.
   - Store AI session transcripts as git notes (trimmed, no PII; the `## AI Session Logs`
     section of the template)? Yes: keep that section in step 5 and run
     `git config notes.rewriteRef refs/notes/ai-logs`. No: leave the section out.
4. **Existing repo: move code into `codebase/`.** Follow [reference/migrate.md](reference/migrate.md).
   - Show the move list (`git mv <dir> codebase/<dir>`) and every path reference to fix, as `file:line old -> new`.
   - Ask "Apply", "Stop", per [ask.md](../commit/reference/ask.md). Stop: leave the branch as is and end. Tell the
     user nothing was moved and the next steps: run `/floatman:init-project` again to retry, or
     drop the branch with `git switch main && git branch -d chore/init-project`.
   - Apply: `git mv` per component, then the path edits. Never copy and delete.
   - Run each component's tests from its new path. Fail: stop and show the output.
5. **Scaffold.** Never overwrite an existing file. Copy from `templates/`:
   - `docs/DR/TEMPLATE.md`, `docs/specs/TEMPLATE-product.md`, `docs/specs/TEMPLATE-tech.md`.
   - `codebase/<component>/AGENTS.md` from `component-AGENTS.md` (`{{project}}`, `{{component}}`),
     for components without one. An existing root `AGENTS.md` that only describes one component
     moves to that component.
   - Root `AGENTS.md` from `templates/AGENTS.md`, placeholders filled (`{{project}}`,
     `{{components}}`, `{{stories}}`; `{{ticket_platform_block}}` in step 6).
     Root `AGENTS.md` exists: add the missing sections only, then show the diff.
   - `.gitignore`: append `.logs/` if missing.
   - `.pre-commit-config.yaml`: only if missing, from `templates/pre-commit-config.yaml`.
     Uncomment one test hook per component and fill in its test command.
6. **Ticket platform.** Follow the chosen adapter's "Setup (init-project)" section
   ([git-bug](../ticket-pick/reference/git-bug.md), [jira](../ticket-pick/reference/jira.md)).
   Then replace `{{ticket_platform_block}}` in `AGENTS.md` with the adapter's "AGENTS.md block",
   its placeholders filled. Setup skipped: fill what is known, `TBD` for the rest.
   An existing `AGENTS.md` with a `Ticket platform:` line keeps it; a different choice: show both, ask.
7. **First decision record.** Ask whether to add `docs/DR/<YYYYMMDD>-ADR001-codebase-layout.md`
   from the DR template: why workflow folders sit at the root and code under `codebase/`.
   No: skip it. Tell the user they can add it later by copying `docs/DR/TEMPLATE.md`.
8. **UI project:** invoke `floatman:design-init`.
9. **End.**
   - Stage only the files this skill created, moved or edited (never `git add -A` or `git add .`).
   - Run `floatman:commit` (it asks yes or no).
   - git-bug: ticket data is pushed separately: `scripts/gb push <remote>`.

End with: mode (new/existing), components, moved paths, files created, ticket platform and its
settings (git-bug identity IDs, or Jira site and project),
and anything skipped.
