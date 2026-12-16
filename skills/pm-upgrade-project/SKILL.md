---
name: pm-upgrade-project
description: Bring a repo already using floatman up to the latest flow - check its setup from pm-init-project against the current templates (floatman folder, full or lite flow, docs/ and design/ templates, .logs/, AGENTS.md sections, components, stories, ticket platform, design tool, AI session logs, pre-commit, test repository) - ask the user to confirm what only they know (including the ticket platform and design tool), then fix the parts they pick. Use when the user asks for floatman pm-upgrade-project.
disable-model-invocation: true
---

# Upgrade project

Setup it checks against: the steps of `floatman:pm-init-project` (read its `SKILL.md`; not installed:
stop, [harness.md, Missing skills](reference/harness.md#missing-skills)) and its templates (copied
here: [templates/](reference/templates/)).
Floatman folder and project files: [harness.md](reference/harness.md#project-files). Ticket platforms:
[tickets menu](reference/tickets/menu.md). Design tools: [design menu](reference/design/menu.md).
Questions and stops: [ask.md](reference/ask.md).

**Input:** a git repo set up by pm-init-project (root `AGENTS.md`).
**Leaves:** a check report. With fixes: branch `chore/pm-upgrade-project`, the fixes staged and
committed through `floatman:commit`. No fixes: nothing changed.

Checks are read-only. Nothing changes before the user picks the fixes in step 4.

## Steps

1. **Preflight.**
   - No root `AGENTS.md`: stop. Tell the user to run `/floatman:pm-init-project`.
   - Read `AGENTS.md`: `Floatman folder:` (`<fm>`, none: `.`), `Flow:`, components table, stories,
     `Ticket platform:`, `Design tool:` (and `Design mode:`), `## AI Session Logs` present or not.
   - Returns: the setup as `AGENTS.md` describes it.
2. **Check.** Run each check, mark it `ok`, `missing` or `drift` with one line of evidence
   (`file:line`, command output). Paths below are under `<fm>` unless they say root.
   - **Folders:** `docs/DR/TEMPLATE.md`, `docs/specs/TEMPLATE-product.md`,
     `docs/specs/TEMPLATE-tech.md`, `docs/qa/README.md`, `docs/qa/TEMPLATE-flow.md`, `docs/GLOSSARY.md`,
     `design/README.md`
     exist. `.gitignore` covers `<fm>.logs/`
     (`git check-ignore -q <fm>.logs/x`). A `docs/` or `design/` also at another place
     (root vs `floatman/` vs `.floatman/`) that holds floatman files: drift.
   - **Templates:** each template differs from the plugin's copy (`diff`): drift, unless the user
     edited it on purpose (`git log` shows a commit that is not pm-init-project's). Show the diff only.
   - **AGENTS.md:** every `##` section of `templates/AGENTS.md` is present; no `{{...}}` left; no
     `codebase/` paths or other paths that no longer exist (`git ls-files` / `test -e`).
     `Floatman version:` matches the plugin's ([harness.md, Version check](reference/harness.md#version-check)).
   - **Flow:** the `Flow:` line says `full` or `lite`: `ok`; no line (it counts as `full`): `missing`;
     another value: `drift`.
   - **Components:** each table row's folder exists; its test command is filled (`TBD` is drift).
     Code folders with a build manifest that no row names: list them.
   - **Stories:** `story:` labels on open tickets (**list-open**) that `AGENTS.md` does not list,
     and listed stories no open ticket uses.
   - **Subsets:** open tickets (**list-open**) with no `subset:` label, or more than one.
   - **Project files** ([harness.md](reference/harness.md#project-files)): a `Ticket adapter:` line
     in `AGENTS.md` (none: drift; the platform is `Ticket platform:`, no line means `git-bug`).
     `docs/floatman/tickets.md` equals `reference/tickets/tickets.md` and
     `docs/floatman/ticket-adapter.md` equals `reference/tickets/<platform>.md`. Design tool not
     `none`: a `Design driver:` line, `docs/floatman/design-tools.md` equals
     `reference/design/design-tools.md` and `docs/floatman/design-driver.md` equals the tool's
     driver in `reference/design/`. Missing or different: drift, show the diff. A repo's own
     adapter or driver (another path): only check that it exists.
   - **Ticket platform:** run the session setup of the plugin's adapter, `reference/tickets/<platform>.md`.
     - git-bug: `git-bug version`; `scripts/gb` exists and is executable; the identity IDs in
       `AGENTS.md` exist (`scripts/gb user`); the user's identity is active
       (`scripts/gb user show --field id`).
     - Jira: the project key is visible (`getVisibleJiraProjects`); story epic keys are not `TBD`.
     - Markdown: `docs/tickets/` exists; every ticket file has the front matter the adapter names.
     - Trello: the board in `AGENTS.md` is visible and has the three named lists.
     - `Ticket adapter: <path>`: the file exists.
   - **AI session logs:** section present: `git config notes.rewriteRef` is `refs/notes/ai-logs`
     and the remote's notes are fetched when it has them (`git ls-remote origin refs/notes/ai-logs`).
     Section absent while the config is set: drift.
   - **Pre-commit:** root `.pre-commit-config.yaml` exists; `pre-commit` installed and
     `.git/hooks/pre-commit` present; each component with a test command has a hook.
   - **Test repository:** every flow file in `docs/qa/` is in the index and every index row has
     its folder; case IDs are unique per feature and match their `<KEY>`; each `Automated:` path
     exists and holds a test named with that case ID (`git grep`). The `## Quality Assurance`
     table has no `TBD` for a level the repo has tests for.
   - **Design:** no `Design tool:` line: drift (an older repo with `design/*.op` is `openpencil`;
     the fix writes the line). Tool not `none`: `design/tokens.json` exists, `design/README.md` is
     more than the pm-init-project stub, the driver's **setup** files exist (`html`: `tokens.css`
     and `components.html`; `openpencil`: `design/*.op`), and its **ready** passes (the driver in
     [reference/design/](reference/design/)). `Design driver: <path>`: the file exists.
   - Returns: the check table.
3. **Confirm.** Show the check table first. Then ask the user, one question per item, per
   [ask.md](reference/ask.md):
   - Floatman folder `<fm>`: still where you want it? `Yes` / `Change` (then repo root,
     `floatman/`, `.floatman/`).
   - Flow `<current>` (no line: say it is missing and counts as full): `Full` / `Lite`, with the
     one-line descriptions of pm-init-project step 3. Picking the current one keeps it;
     a missing or `drift` line is a fix for step 4 whatever the pick, `Full` included.
   - Components (show the table): still right? `Yes` / `Edit` (open answer).
   - Stories (show the list and the step-2 gaps): still right? `Yes` / `Edit` (open answer).
   - Ticket platform `<platform>`: still right? `Yes` / `Change` (then the menu in
     [tickets menu](reference/tickets/menu.md), with its costs and compatibility note).
   - Design tool `<tool>` (and mode): still right? `Yes` / `Change` (then the menu in
     [design menu](reference/design/menu.md)). `none` means no UI.
   - AI session logs as git notes: on or off; still right? `Yes` / `No`.
   - Returns: the confirmed setup and the changes the user asked for.
4. **Pick fixes.** List each fix: a `missing` or `drift` check, or a change from step 3, with
   exactly what it does (file created, lines added, command run, `git mv` list). Ask which to apply
   with one multi-choice question (`:::question-multi`). None picked, or all `ok` and
   nothing changed: say the setup is healthy, end.
5. **Fix.** Tree not clean: stop and show it. `git switch -c chore/pm-upgrade-project` (never fix on
   `main`). Apply each picked fix the way pm-init-project does it:
   - Missing files and sections: pm-init-project step 4 (never overwrite; existing `AGENTS.md`: add
     the missing sections only, show the diff).
   - Template drift: replace only on a yes per file, after showing the diff.
   - Project files: copy the plugin's file over the project's after showing the diff (a yes per
     file), and add a missing `Ticket adapter:` or `Design driver:` line, as pm-init-project step 5
     and design-init step 5 write them.
   - Ticket platform: the adapter's "Setup (pm-init-project)" and its "AGENTS.md block". A platform
     change never moves existing tickets: list the open ones and tell the user to carry them over
     (or ask to re-create them with **create**, one yes for all).
   - Floatman folder change: pm-init-project step 6 (`git mv`, then path edits; asks "Apply").
   - Design tool set, changed or UI turned on: invoke `floatman:design-init` (it asks for the tool,
     runs its **setup** and rewrites the AGENTS.md block). UI turned off: `Design tool: none`.
   - Flow: set the `Flow:` line in `AGENTS.md` to `full` or `lite`; none: add it under
     `Floatman version:` (no such line: under `Floatman folder:`, else first in `## Repo Layout`).
     Nothing else changes.
   - Components, stories, AI session logs: edit `AGENTS.md` and `.pre-commit-config.yaml`; git
     notes on: `git config notes.rewriteRef refs/notes/ai-logs`.
   - Subsets: propose one `subset:` per ticket (`type:test` → `qa`, `type:docs` → `docs`, else
     `engineering`), one yes for all, then **label-add** / **label-rm**.
   - Test repository: add missing index rows; an `Automated:` path that no longer exists becomes
     `pending`; duplicate IDs: show them, the user picks which keeps the ID (the other gets the next).
   - Tool installs (`git-bug`, `pre-commit`) and `pre-commit install`: tell the user the command,
     never run an install yourself.
   - Returns: files changed and commands run.
6. **Check again.** Rerun the step-2 checks for the fixed items. Still failing: show the output.
   Then set `Floatman version:` in `AGENTS.md` to the plugin's version (add the line under
   `Floatman folder:` if missing), so flow stops telling the user to upgrade.
7. **End.**
   - Stage only the files this skill changed (never `git add -A` or `git add .`).
   - Run `floatman:commit` (it asks yes or no).

End with: the check table (before and after), the confirmed setup, fixes applied, fixes skipped,
and commands left for the user.
