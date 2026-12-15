# Tech Spec: Native install for Codex and OpenCode

**Ticket:** TICKET011 (4c74d53)
**Status:** Approved
**Date:** December 15, 2026
**Authors:** thefloatman, Claude
**Product Spec:** [product.md](product.md)
**Related:** TICKET011

---

## Summary

Three manifests point three agents at the same `skills/` folder. Codex reads a marketplace file
and a Codex manifest; OpenCode installs the repo from GitHub as a plugin package whose only job is
to add `skills/` to OpenCode's skill paths. `scripts/check_skills.py` fails when the manifests
disagree on the version.

## Design

```mermaid
flowchart LR
  CM[.claude-plugin/marketplace.json] --> CP[.claude-plugin/plugin.json]
  AM[.agents/plugins/marketplace.json]:::changed --> XP[.codex-plugin/plugin.json]:::changed
  PJ[package.json]:::changed --> OP[opencode.ts]:::changed
  CP --> SK[skills/]
  XP -->|skills: ./skills/| SK
  OP -->|config hook adds skills path| SK
  VC[check_skills.py INS checks]:::changed -.->|same version| CP
  VC -.-> XP
  VC -.-> PJ
  classDef changed stroke-width:3px
```
*New files in bold outline. Every install ends at `skills/`; the check ties the three versions.*

Answers to the product spec's open questions:

1. **Codex plugin path:** the marketplace entry uses `source.path: "./"` (the repo root), like
   the Claude marketplace. Fallback if Codex refuses it: `plugins/floatman` as a symlink to `..`.
2. **Codex manifest:** `.codex-plugin/plugin.json` with an explicit `"skills": "./skills/"`, not
   the portable root `plugin.json`. The portable layout auto-discovers parts from the root, which
   could pick up the Claude-only `hooks/hooks.json` and `agents/`; the explicit field names skills
   only. It also keeps the root free of a second `plugin.json` next to `.claude-plugin/`.
   Since TICKET013 (ADR003) the manifest also names its own `hooks/codex-hooks.json`; it still
   never uses Claude's `hooks/hooks.json`.
3. **OpenCode:** a root `package.json` (`name`, `version`, `type: module`, `main: opencode.ts`) and
   `opencode.ts`, a plugin whose `config` hook adds the absolute path of the package's `skills/`
   to the config's skill paths (`@opencode-ai/plugin` `Hooks.config`; SDK config
   `skills.paths`). No dependencies. The spike proves it with `opencode plugin add` from a local
   path. Spike fails: delete both files and keep the README's clone path.

## Data & API Changes

None. No runtime code outside `opencode.ts` (a few lines, no dependencies).

## Testing

Cases in [docs/qa/install/native-install.md](../../qa/install/native-install.md): static checks
in `scripts/check_skills.py` (manifests wired, versions equal, upgrade skill names the commands).
No real-install test cases: the local OpenCode spike is the only live check.
