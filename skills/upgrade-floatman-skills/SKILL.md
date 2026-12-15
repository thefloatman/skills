---
name: upgrade-floatman-skills
description: Update the floatman skills on this machine to the latest version (Claude Code, Codex or OpenCode plugin update, git pull or npx skills update, matching how they were installed), then rerun setup-floatman-skills' tool checks for anything the new version needs. Use when the user asks for floatman upgrade-floatman-skills, or when flow says floatman changed.
disable-model-invocation: true
---

# Upgrade floatman skills

Harness capabilities (**bold**) and terms: [harness.md](reference/harness.md).
Questions and stops: [ask.md](reference/ask.md).

**Input:** floatman installed on this machine. Per repo upgrade is `pm-upgrade-project`.
**Leaves:** the skills at the latest version, and setup-floatman-skills' check table for it. Never
changes a repo.

## Steps

1. **Find the install.** Note the current version (`version` in
   `<skill dir>/../../.claude-plugin/plugin.json`, else `unknown`), then the install kind:
   - Codex plugin: `<skill dir>` is under `~/.codex/plugins/cache/` (`codex plugin list --json`
     names floatman).
   - OpenCode plugin (when not Codex): `opencode plugin list` names floatman and `<skill dir>` is
     not a git clone.
   - Claude Code plugin: this skill runs as `floatman:<name>`.
   - Clone: `<skill dir>/../..` is a git repo of floatman-skills (`git -C <dir> remote -v`).
   - Copied by `npx skills`: neither.
   Returns: install kind and version.
2. **Update.** Show the command and run it after the user's yes per ask.md:
   - Codex plugin: `codex plugin marketplace upgrade floatman`.
   - OpenCode plugin: `opencode plugin update floatman`.
   - Claude Code plugin: `claude plugin marketplace update floatman`, then `claude plugin update floatman@floatman`.
   - Clone: `git -C <dir> pull --ff-only`. Local changes or not a fast-forward: stop and show it.
   - Copied: `npx skills@latest update`.
   Failed: report the output, stop.
3. **New version.** Read the version again. Same as before: say it is up to date. Changed: tell the
   user to restart the agent so the new skill text loads (Claude Code, Codex and OpenCode need it for plugin updates).
4. **Check tools.** Run `floatman:setup-floatman-skills` from its step 1 (a new version may need a
   new tool); it is a user-invoked skill: read its `SKILL.md` and follow it. Not installed: tell the
   user to install it ([harness.md, Missing skills](reference/harness.md#missing-skills)).
5. **End.** Two lines: old and new version, tools still missing. Next: `/floatman:pm-upgrade-project`
   in each repo that uses floatman.
