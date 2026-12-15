---
id: 4c74d53
title: TICKET011 - skills: native install for Codex and OpenCode
status: closed
labels: [type:feature, subset:engineering, story:native-install, skills]
created: 2026-12-15
---
As a Codex or OpenCode user, I want to install and update floatman with my agent's own plugin
command, so that I get it the way my agent installs things and it updates like a plugin, not as
hand-updated copies.

Acceptance:
- Given a machine with Codex and no floatman, When the user runs
  `codex plugin marketplace add thefloatman/floatman-skills` and enables the plugin, Then every
  floatman skill is listed in Codex.
- Given a Codex install at an older version, When the user runs `codex plugin marketplace upgrade`,
  Then the skills match the latest release.
- Given the spike says yes and a machine with OpenCode and no floatman, When the user runs
  `opencode plugin add github:thefloatman/floatman-skills`, Then every floatman skill is listed in
  OpenCode.
- Given the spike says no, When an OpenCode user follows the README, Then the clone and
  `opencode.json` steps work as written.
- Given a release where one manifest's `version` differs, When the repo's checks run, Then they
  fail and name the manifest.
- Given a Codex or OpenCode plugin install, When the user runs `upgrade-floatman-skills`, Then it
  names the install kind and updates it with that agent's command.

Technical notes:
- Spec: docs/specs/native-install/product.md
- Captured: 2026-12-15
- Skills only: the eng-reviewer subagent and the terminal notice hook stay Claude-only.
- Open questions in the spec: Codex plugin at the marketplace root (`./`) or under `plugins/`;
  root `plugin.json` or `.codex-plugin/plugin.json`; can an OpenCode plugin register `skills/`
  (the spike).
- INVEST: not Small (Codex plugin, OpenCode spike and plugin, version check, README, setup and
  upgrade skills). The user chose to build it as one ticket, in one go.

Terms:
- **Native install**: the install command a coding agent offers for itself (Claude Code plugin,
  Codex plugin, OpenCode plugin). Avoid: plugin install, marketplace install. (Already in
  docs/GLOSSARY.md.)

## Comments

### 2026-12-15 claude
Picked. Built as one ticket instead of split (user's choice); the OpenCode spike is the build's first step.

### 2026-12-15 claude
Landed on main (squash of bb4d524, a4850e7).
