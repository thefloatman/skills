# Install: Native install

**Feature:** install (`INS`)
**Flow:** a Codex or OpenCode user installs and updates floatman with the agent's own plugin command; every manifest carries one version
**Related:** [native-install spec](../../specs/native-install/product.md), [tech spec](../../specs/native-install/tech.md), TICKET011

```mermaid
flowchart LR
  user([Codex or OpenCode user]) --> add[agent's plugin add command]
  add --> man[manifest points at skills/]
  man --> listed([every skill listed])
  man -- wrong path --> none([skills missing])
  release([new release]) --> ver{all manifests same version?}
  ver -- yes --> up[agent's update command] --> listed
  ver -- no --> fail([checks fail, name the manifest])
```

---

## INS-001 The Codex marketplace leads to every skill

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET011, TICKET013
- **Automated:** `scripts/check_skills.py::INS-001 the Codex marketplace leads to every skill`
- **Needs:** none
- **Preconditions:** the repo checkout

**Steps**

1. Read `.agents/plugins/marketplace.json`, follow the `floatman` entry's `source.path` to
   `.codex-plugin/plugin.json`, and follow its `skills` path.

**Expected**

- The path exists and holds every folder of `skills/` that has a `SKILL.md`.
- The manifest names no agents or MCP servers; its `hooks` path, if any, is not `hooks/hooks.json`
  (Claude Code's file, TICKET013).

## INS-002 The OpenCode plugin adds the skills folder

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET011
- **Automated:** `scripts/check_skills.py::INS-002 the OpenCode plugin adds the skills folder`
- **Needs:** none
- **Preconditions:** the repo checkout; the spike said yes

**Steps**

1. Read `package.json` and follow `main` to the plugin file.

**Expected**

- The plugin file exists and adds the package's own `skills/` folder to the skill paths.

## INS-003 Plugin versions match

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET011
- **Automated:** `scripts/check_skills.py::INS-003 plugin versions match`
- **Needs:** none
- **Preconditions:** a repo where one manifest's `version` differs

**Steps**

1. Run `python3 scripts/check_skills.py`.

**Expected**

- It fails and names the manifest whose version differs from `.claude-plugin/plugin.json`.
- With all versions equal, it passes.

## INS-004 upgrade-floatman-skills updates a Codex or OpenCode install

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET011
- **Automated:** `scripts/check_skills.py::INS-004 upgrade-floatman-skills updates Codex and OpenCode installs`
- **Needs:** none
- **Preconditions:** the repo checkout

**Steps**

1. Read `skills/upgrade-floatman-skills/SKILL.md`.

**Expected**

- It names the Codex plugin and OpenCode plugin install kinds, and their update commands
  (`codex plugin marketplace upgrade`, `opencode plugin update`).
