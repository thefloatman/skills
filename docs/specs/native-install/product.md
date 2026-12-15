# Product Spec: Native install for Codex and OpenCode

**Ticket:** story `native-install` (one story ticket; split with pm-ticket-split when picked up)
**Status:** Approved
**Date:** December 15, 2026
**Authors:** thefloatman, Claude
**Related:** [README.md, Installation](../../../README.md#installation-30-second-setup), `skills/setup-floatman-skills`, `skills/upgrade-floatman-skills`

---

## Problem

Claude Code users install floatman with one command and update it from the `/plugin` menu. Codex
and OpenCode users have no **Native install**: they either copy the skills with `npx skills add`
(editable copies, updated by hand) or, on OpenCode, clone the repo and edit `opencode.json` by hand.
Neither feels like the way their agent installs things, and neither updates like a plugin.

## Users & Goals

- **Codex user:** installs floatman with Codex's own plugin command and updates it the same way.
- **OpenCode user:** installs floatman with OpenCode's own plugin command and updates it the same way.
- **Maintainer (thefloatman):** ships one version to every agent without keeping copies in sync.

## Scope

- In:
  - A Codex plugin and marketplace file in the repo, so
    `codex plugin marketplace add thefloatman/floatman-skills` installs it and
    `codex plugin marketplace upgrade` updates it. It uses `skills/` in place, no copies.
  - A spike: can an OpenCode plugin installed with
    `opencode plugin add github:thefloatman/floatman-skills` register the repo's `skills/`?
  - Spike works: a small OpenCode plugin (TS) that registers `skills/`.
    Spike fails: OpenCode keeps today's path (clone, then `"skills": [...]` in `opencode.json`);
    only the README is polished.
  - One version in every plugin manifest (Claude, Codex, OpenCode); a check fails when they differ.
  - README: one **Native install** section per agent (Claude Code, Codex, OpenCode), plus the
    existing `npx skills add` path for any agent.
  - `setup-floatman-skills` and `upgrade-floatman-skills` recognise the Codex and OpenCode plugin
    installs (find, check, update).
- Out:
  - The `eng-reviewer` subagent and the terminal notice hook for Codex or OpenCode: they stay
    Claude-only, and the skills already fall back without them.
  - Changes to the Claude plugin or the `npx skills add` path.
  - Other agents (Pi, Cursor, ...): they keep `npx skills add`.
  - Publishing to an npm registry.

## User Flows

```mermaid
flowchart LR
  R[README: Installation] -->|picks Codex| C1[codex plugin marketplace add]
  R -->|picks OpenCode| O1[opencode plugin add github:...]
  R -->|picks Claude Code| CL[claude plugin install, unchanged]
  C1 --> C2[skills listed in Codex]
  O1 -->|spike works| O2[skills listed in OpenCode]
  O1 -.->|spike fails| O3[clone + skills in opencode.json]
  C2 -->|new release| U[upgrade-floatman-skills or the agent's update command]
  O2 -->|new release| U
  U --> V[same version on every agent]
```
*Each agent installs floatman with its own command; one release reaches all of them at the same
version. The dashed path is OpenCode's fallback if the spike fails.*

## Requirements

1. The Codex marketplace lists one plugin, `floatman`, whose skills come from the repo's `skills/`.
2. A Codex install exposes every skill in `skills/` and nothing Claude-only (subagent, hooks).
3. The OpenCode spike ends in a written yes or no, with the command it tried and what happened.
4. Spike yes: an OpenCode plugin install exposes every skill in `skills/`.
5. Every plugin manifest carries the same `version`; the repo's checks fail when one differs.
6. The README's Installation section has a **Native install** block for Claude Code, Codex and
   OpenCode, each with install and update commands.
7. `upgrade-floatman-skills` detects a Codex or OpenCode plugin install and updates it with that
   agent's command.

## Acceptance Criteria

- Given a machine with Codex and no floatman, when the user runs
  `codex plugin marketplace add thefloatman/floatman-skills` and enables the plugin, then every
  floatman skill is listed in Codex.
- Given a Codex install at an older version, when the user runs `codex plugin marketplace upgrade`,
  then the skills match the latest release.
- Given the spike says yes and a machine with OpenCode and no floatman, when the user runs
  `opencode plugin add github:thefloatman/floatman-skills`, then every floatman skill is listed in
  OpenCode.
- Given the spike says no, when an OpenCode user follows the README, then the clone and
  `opencode.json` steps work as written.
- Given a release where one manifest's `version` differs, when the repo's checks run, then they
  fail and name the manifest.
- Given a Codex or OpenCode plugin install, when the user runs `upgrade-floatman-skills`, then it
  names the install kind and updates it with that agent's command.

## Open Questions

- Can a Codex plugin sit at the marketplace root (`source.path: "./"`)? The docs only show
  `./plugins/<name>`. Engineering decides; fallback is a `plugins/floatman` entry that points back
  at the root. (Owner: engineering, during the Codex ticket.)
- Can an OpenCode plugin register a `skills/` folder? The spike answers it. (Owner: engineering.)
- Which manifest format for Codex: the portable root `plugin.json` or `.codex-plugin/plugin.json`?
  Engineering decides; pick the one that does not clash with `.claude-plugin/`.

## Terms

- **Native install**: added to `docs/GLOSSARY.md`.
