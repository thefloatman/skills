---
name: refresh-project
description: Check that a repo's floatman setup from init-project still works - floatman folder, docs/ and design/ templates, .logs/, AGENTS.md sections, components, stories, ticket platform, AI session logs, pre-commit - ask the user to confirm what only they know, then fix the parts they pick. Use for /floatman:refresh-project.
disable-model-invocation: true
---

# Refresh project

Setup it checks against: [../init-project/SKILL.md](../init-project/SKILL.md) and its
[templates/](../init-project/templates/).
Floatman folder and ticket platforms: [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).
Questions and stops: [ask.md](../commit/reference/ask.md).

**Input:** a git repo set up by init-project (root `AGENTS.md`).
**Leaves:** a check report. With fixes: branch `chore/refresh-project`, the fixes staged and
committed through `floatman:commit`. No fixes: nothing changed.

Checks are read-only. Nothing changes before the user picks the fixes in step 4.

## Steps

1. **Preflight.**
   - No root `AGENTS.md`: stop. Tell the user to run `/floatman:init-project`.
   - Read `AGENTS.md`: `Floatman folder:` (`<fm>`, none: `.`), components table, stories,
     `Ticket platform:`, `## AI Session Logs` present or not.
   - Returns: the setup as `AGENTS.md` describes it.
2. **Check.** Run each check, mark it `ok`, `missing` or `drift` with one line of evidence
   (`file:line`, command output). Paths below are under `<fm>` unless they say root.
   - **Folders:** `docs/DR/TEMPLATE.md`, `docs/specs/TEMPLATE-product.md`,
     `docs/specs/TEMPLATE-tech.md`, `design/README.md` exist. `.gitignore` covers `<fm>.logs/`
     (`git check-ignore -q <fm>.logs/x`). A `docs/` or `design/` also at another place
     (root vs `floatman/` vs `.floatman/`) that holds floatman files: drift.
   - **Templates:** each template differs from the plugin's copy (`diff`): drift, unless the user
     edited it on purpose (`git log` shows a commit that is not init-project's). Show the diff only.
   - **AGENTS.md:** every `##` section of `templates/AGENTS.md` is present; no `{{...}}` left; no
     `codebase/` paths or other paths that no longer exist (`git ls-files` / `test -e`).
   - **Components:** each table row's folder exists; its test command is filled (`TBD` is drift).
     Code folders with a build manifest that no row names: list them.
   - **Stories:** `story:` labels on open tickets (**list-open**) that `AGENTS.md` does not list,
     and listed stories no open ticket uses.
   - **Ticket platform:** run the adapter's session setup.
     - git-bug: `git-bug version`; `scripts/gb` exists and is executable; the identity IDs in
       `AGENTS.md` exist (`scripts/gb user`); the user's identity is active
       (`scripts/gb user show --field id`).
     - Jira: the project key is visible (`getVisibleJiraProjects`); story epic keys are not `TBD`.
   - **AI session logs:** section present: `git config notes.rewriteRef` is `refs/notes/ai-logs`
     and the remote's notes are fetched when it has them (`git ls-remote origin refs/notes/ai-logs`).
     Section absent while the config is set: drift.
   - **Pre-commit:** root `.pre-commit-config.yaml` exists; `pre-commit` installed and
     `.git/hooks/pre-commit` present; each component with a test command has a hook.
   - **Design:** `design/*.op` and `design/tokens.json` exist (UI projects); `design/README.md`
     is only the init-project stub while `.op` exists: drift.
   - Returns: the check table.
3. **Confirm.** Show the check table first. Then ask the user, one question per item, per
   [ask.md](../commit/reference/ask.md):
   - Floatman folder `<fm>`: still where you want it? `Yes` / `Change` (then repo root,
     `floatman/`, `.floatman/`).
   - Components (show the table): still right? `Yes` / `Edit` (open answer).
   - Stories (show the list and the step-2 gaps): still right? `Yes` / `Edit` (open answer).
   - UI project: `design/*.op` present or not; still right? `Yes` / `No`.
   - AI session logs as git notes: on or off; still right? `Yes` / `No`.
   - Returns: the confirmed setup and the changes the user asked for.
4. **Pick fixes.** List each fix: a `missing` or `drift` check, or a change from step 3, with
   exactly what it does (file created, lines added, command run, `git mv` list). Ask which to apply
   with one `:::question-multi` (AskUserQuestion `multiSelect`). None picked, or all `ok` and
   nothing changed: say the setup is healthy, end.
5. **Fix.** Tree not clean: stop and show it. `git switch -c chore/refresh-project` (never fix on
   `main`). Apply each picked fix the way init-project does it:
   - Missing files and sections: init-project step 4 (never overwrite; existing `AGENTS.md`: add
     the missing sections only, show the diff).
   - Template drift: replace only on a yes per file, after showing the diff.
   - Ticket platform: the adapter's "Setup (init-project)" and its "AGENTS.md block".
   - Floatman folder change: init-project step 6 (`git mv`, then path edits; asks "Apply").
   - UI turned on: invoke `floatman:design-init`.
   - Components, stories, AI session logs: edit `AGENTS.md` and `.pre-commit-config.yaml`; git
     notes on: `git config notes.rewriteRef refs/notes/ai-logs`.
   - Tool installs (`git-bug`, `pre-commit`) and `pre-commit install`: tell the user the command,
     never run an install yourself.
   - Returns: files changed and commands run.
6. **Check again.** Rerun the step-2 checks for the fixed items. Still failing: show the output.
7. **End.**
   - Stage only the files this skill changed (never `git add -A` or `git add .`).
   - Run `floatman:commit` (it asks yes or no).

End with: the check table (before and after), the confirmed setup, fixes applied, fixes skipped,
and commands left for the user.
