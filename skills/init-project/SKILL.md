---
name: init-project
description: Set up a repo, new or existing, for the floatman workflow - codebase/ layout, AGENTS.md rules, docs/DR and docs/specs templates, git-bug with a claude identity, session logs and the design/ folder. Use for /floatman:init-project [components].
argument-hint: "[components]"
disable-model-invocation: true
---

# Init project

Components (optional, comma-separated): `$ARGUMENTS`

Templates: [templates/](templates/). Moving code: [reference/migrate.md](reference/migrate.md).
git-bug commands: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** a git repo, new or existing.
**Leaves:** branch `chore/init-project` with this layout, all changes staged, nothing committed:

```
AGENTS.md              workflow rules
docs/DR/  docs/specs/  decision records and specs
design/                brand guide, tokens, components (UI projects only)
scripts/gb             worktree-safe git-bug wrapper
codebase/<component>/  backend, cli, frontend, ... each with its own AGENTS.md
.logs/                 session logs, gitignored
```

Workflow folders live at the root; code lives only under `codebase/`.

## Steps

1. **Preflight.**
   - Not a git repo: ask whether to run `git init`.
   - Tree not clean (`git status --porcelain`): stop and show it. Never stash or discard.
   - Not on `main`: ask whether to start from the current branch.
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
   - Does the project have a UI? Yes: step 8 runs design-init.
4. **Existing repo: move code into `codebase/`.** Follow [reference/migrate.md](reference/migrate.md).
   - Show the move list (`git mv <dir> codebase/<dir>`) and every path reference to fix, as `file:line old -> new`.
   - Ask with AskUserQuestion: "Apply", "Stop". Stop: leave the branch as is and end.
   - Apply: `git mv` per component, then the path edits. Never copy and delete.
   - Run each component's tests from its new path. Fail: stop and show the output.
5. **Scaffold.** Never overwrite an existing file. Copy from `templates/`:
   - `docs/DR/TEMPLATE.md`, `docs/specs/TEMPLATE-product.md`, `docs/specs/TEMPLATE-tech.md`.
   - `scripts/gb`, then `chmod +x scripts/gb`.
   - `codebase/<component>/AGENTS.md` from `component-AGENTS.md` (`{{project}}`, `{{component}}`),
     for components without one. An existing root `AGENTS.md` that only describes one component
     moves to that component.
   - Root `AGENTS.md` from `templates/AGENTS.md`, placeholders filled (`{{project}}`,
     `{{components}}`, `{{stories}}`; `{{design_system}}` is `none yet` until design-init runs).
     Root `AGENTS.md` exists: add the missing sections only, then show the diff.
   - `.gitignore`: append `.logs/` if missing.
   - `.pre-commit-config.yaml`: only if missing, from `templates/pre-commit-config.yaml`.
     Uncomment one test hook per component and fill in its test command.
6. **git-bug.**
   - `git-bug version` fails: tell the user to install it (`brew install git-bug`) and skip this step.
   - User identity: `scripts/gb user show --field id`. None: ask the user's name and email, then
     `scripts/gb user new -n <name> -e <email> --non-interactive` and `scripts/gb user adopt <id>`.
   - Claude identity: `scripts/gb user` lists it. Missing:
     `scripts/gb user new -n claude -e claude@anthropic.com --non-interactive`.
     Then `scripts/gb user adopt <user-id>`: only the first identity in a repo is adopted on creation.
   - Fill `{{claude_id}}` and `{{user_id}}` in `AGENTS.md` with the 7-char IDs.
   - The user identity must be active at the end.
7. **First decision record.** Ask whether to add `docs/DR/<YYYYMMDD>-ADR001-codebase-layout.md`
   from the DR template: why workflow folders sit at the root and code under `codebase/`.
8. **UI project:** invoke `floatman:design-init`.
9. **End.**
   - Stage only the files this skill created, moved or edited (never `git add -A` or `git add .`).
   - Ask the user to run `/floatman:commit`.
   - git-bug data is pushed separately: `scripts/gb push <remote>`.

End with: mode (new/existing), components, moved paths, files created, git-bug identity IDs,
and anything skipped.
