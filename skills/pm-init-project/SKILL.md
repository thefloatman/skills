---
name: pm-init-project
description: Set up a repo, new or existing, for the floatman workflow - docs/DR and docs/specs templates, design/ folder and .logs/ session logs (at the root, in floatman/ or in .floatman/), AGENTS.md rules the ticket platform (Markdown, git-bug, Jira or Trello) and the design tool, each picked from a menu sorted by token cost. Leaves the code layout alone. Use when the user asks for floatman pm-init-project [components].
argument-hint: "[components]"
disable-model-invocation: true
---

# Init project

Components (optional, comma-separated): `$ARGUMENTS`

Templates: [templates/](templates/).
Ticket platforms and their adapters: [tickets menu](reference/tickets/menu.md); this skill writes the
[project files](reference/harness.md#project-files) the other skills read.
Floatman folder rule: [harness.md, Floatman folder](reference/harness.md#floatman-folder).

**Input:** a git repo, new or existing.
**Leaves:** branch `chore/pm-init-project` with this layout, all changes staged, nothing committed:

```
AGENTS.md                 workflow rules, at the repo root
<fm>docs/GLOSSARY.md      the project's own terms
<fm>docs/floatman/        ticket and design files the skills read
<fm>docs/DR/  docs/specs/ decision records and specs
<fm>docs/qa/              test repository: cases per feature and flow
<fm>design/               brand guide, tokens, components
<fm>.logs/                session logs, gitignored
scripts/gb                worktree-safe git-bug wrapper (git-bug only)
```

`<fm>` is the chosen floatman folder: empty (repo root), `floatman/` or `.floatman/`.
Code stays where it is. This skill never moves, creates or restructures code folders.

## Steps

1. **Preflight.** Yes/no questions in this skill follow [ask.md](reference/ask.md).
   - Not a git repo: ask yes or no to run `git init`. No: stop. Tell the user to run `git init`
     (or open the repo's root folder), then `/floatman:pm-init-project` again.
   - Tree not clean (`git status --porcelain`): stop and show it. Never stash or discard.
   - Not on `main`: ask yes or no to start from the current branch. No: stop. Tell the user to
     run `git switch main`, then `/floatman:pm-init-project` again.
   - `git switch -c chore/pm-init-project`. Never commit on `main`.
2. **Detect.**
   - Existing: the repo has a build manifest (`pyproject.toml`, `package.json`, `go.mod`,
     `pubspec.yaml`, `Cargo.toml`, `pom.xml`, `*.csproj`) anywhere outside dependency folders.
     Otherwise new.
   - Read any existing `AGENTS.md` / `CLAUDE.md`. Their rules stay.
   - A root `docs/` or `design/` that is not floatman's (a docs site, assets): note it for step 3.
   - Returns: mode, code folders found, existing `Floatman folder:` line, clashing folders.
3. **Ask** per [ask.md](reference/ask.md):
   - Floatman folder, options in this order:
     - `Repo root`: `docs/`, `design/`, `.logs/` at the root.
     - `floatman/`: one visible folder, no clash with an existing `docs/`.
     - `.floatman/`: one hidden folder.
     Default: an existing `Floatman folder:` line, else `floatman/` when step 2 found a clash,
     else `Repo root`. Put the default first and say why.
   - Flow, how much `/floatman:flow` does for each request, options in this order:
     - `Full`: spec, tickets, research, an approved plan, AI review.
     - `Lite`: you approve a short plan, then the diff; no subagents, specs or AI review.
     Default: an existing `Flow:` line, else `Full`. Both create the same files;
     `/floatman:pm-upgrade-project` switches it later.
   - Components: labels for tickets and test hooks, not folders. Default: `$ARGUMENTS`, else the
     code folders found, else `backend, cli, frontend`.
   - Initial `story:` labels (epics). Free text through "Other".
   - Ticket platform: an existing `Ticket platform:` line in `AGENTS.md`: ask `Keep <platform>` /
     `Change` first. Otherwise, or Change: the menu in
     [tickets menu](reference/tickets/menu.md), in its order, with its cost and needs
     lines and, for an external tracker, its compatibility note. No default, no recommendation.
   - Does the project have a UI? Yes: step 8 runs design-init, which asks for the design tool.
     No: `design/` gets only its README.
   - Store AI session transcripts as git notes (trimmed, no PII; the `## AI Session Logs`
     section of the template)? Yes: keep that section in step 4 and run
     `git config notes.rewriteRef refs/notes/ai-logs`. No: leave the section out.
   - Returns: `<fm>`, flow, components, stories, platform, UI yes/no, git notes yes/no.
4. **Scaffold.** Never overwrite an existing file. Copy from `templates/`, each path under `<fm>`:
   - `docs/DR/TEMPLATE.md`, `docs/specs/TEMPLATE-product.md`, `docs/specs/TEMPLATE-tech.md`,
     `docs/qa/README.md`, `docs/qa/TEMPLATE-flow.md`, `docs/GLOSSARY.md`.
   - `design/README.md` with one line: run `/floatman:design-init` to set up the design system.
     Skip it when the project has a UI (step 8 writes it).
   - `.gitignore`: append `<fm>.logs/` if missing. Sessions create the folder.
   - Root `AGENTS.md` from `templates/AGENTS.md`, placeholders filled (`{{project}}`, `{{fm}}`,
     `{{fm_dir}}`, `{{version}}`, `{{flow}}`, `{{components}}`, `{{stories}}`; `{{ticket_platform_block}}` in step 5, `{{design_tool_block}}` in step 8).
     `{{fm}}` is `<fm>`; `{{fm_dir}}` is `.`, `floatman` or `.floatman`.
     `{{version}}` is `version` from `../../.claude-plugin/plugin.json`, else `unknown`.
     `{{flow}}` is `full` or `lite`.
     Fill the component table: one row per component, its folder (`.` for root code, `TBD` when
     none yet) and test command. Root `AGENTS.md` exists: add the missing sections only, and
     set its `Flow:` line to the choice (none: add it under `Floatman version:`, else
     `Floatman folder:`, else first in `## Repo Layout`), then show the diff.
     Fill the `## Quality Assurance` table: per level, the command and framework found in the repo
     (test scripts, `playwright.config.*`, `cypress.config.*`, test folders), `TBD` when none.
   - `.pre-commit-config.yaml`: only if missing, from `templates/pre-commit-config.yaml`.
     Uncomment one test hook per component that has tests; fill in its folder and test command.
   - Returns: files created and edited.
5. **Ticket platform.** Follow the chosen adapter's "Setup (pm-init-project)" section
   (adapters listed in [tickets menu](reference/tickets/menu.md)).
   Then replace `{{ticket_platform_block}}` in `AGENTS.md` with the adapter's "AGENTS.md block",
   its placeholders filled, plus the line `Ticket adapter: <fm>docs/floatman/ticket-adapter.md`.
   Setup skipped: fill what is known, `TBD` for the rest.
   Copy `reference/tickets/tickets.md` to `<fm>docs/floatman/tickets.md` and the adapter to
   `<fm>docs/floatman/ticket-adapter.md`: every ticket skill reads them there.
   An existing `AGENTS.md` with a `Ticket platform:` line keeps it; a different choice: show both, ask.
6. **Move an earlier layout.** Only when an existing `Floatman folder:` line differs from the
   choice: list `git mv <old>/docs <new>/docs` (and `design`, `.logs`) and every path that names
   the old folder (`git grep -n "<old>/\(docs\|design\)/"`). Ask "Apply", "Skip", per
   [ask.md](reference/ask.md). Apply: `git mv`, then the path edits. Never copy and delete.
7. **First decision record.** Ask whether to add `<fm>docs/DR/<YYYYMMDD>-ADR001-floatman-layout.md`
   from the DR template: where the floatman folders live and why, and that code layout is the
   project's own choice. No: skip it. Tell the user they can add it later by copying the template.
8. **Design.** UI project: invoke `floatman:design-init`; it asks for the design tool and fills
   `{{design_tool_block}}`. No UI: replace `{{design_tool_block}}` with `Design tool: none` and the
   line `- No UI. Run /floatman:design-init to add a design tool.`
9. **End.**
   - Stage only the files this skill created, moved or edited (never `git add -A` or `git add .`).
   - Run `floatman:commit` (it asks yes or no).
   - git-bug: ticket data is pushed separately: `scripts/gb push <remote>`.

End with: mode (new/existing), floatman folder, flow, components, files created, moved paths (if any),
ticket platform and its settings (git-bug identity IDs, Jira site and project, Trello board), design
tool and mode, and anything skipped.
