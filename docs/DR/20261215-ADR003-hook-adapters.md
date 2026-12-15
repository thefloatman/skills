# ADR003: One hook core, one thin adapter per agent

**Status:** Accepted
**Date:** December 15, 2026
**Authors:** thefloatman, Claude
**Impacted Domain / Area:** hooks, plugins
**Related:** ADR001, [native-install spec](../specs/native-install/product.md), [platform-neutral-hooks spec](../specs/platform-neutral-hooks/product.md)

---

## Context

While flow or a loop runs, a permission prompt in the terminal blocks the agent, and the user
reading the Plannotator Inbox does not see it. The **Terminal notice** fixes that: a hook posts
"go to the terminal" on the flow's Inbox thread. Today it exists only for Claude Code.

Skills are already apart from the hook: they only write the marker file
`<git-dir>/floatman-inbox-thread`. What ties the hook to Claude is its registration
(`hooks/hooks.json`, event `Notification`) and the script reading Claude's event JSON
(`message`, `cwd`). Codex (`PermissionRequest`) and OpenCode (`permission.asked`) have their own
events and payloads, and more agents (Gemini CLI, Pi, Antigravity) will come.

```mermaid
flowchart LR
  S[skills] -->|write| M[marker file]
  CC[Claude Code Notification] --> T[terminal_notice.py reads Claude JSON]
  M --> T --> I[Inbox thread]
```
*One agent, one script that knows that agent's event shape. A second agent has no way in.*

## Options

### Option A: One full script per agent
- Pros: each script fits its agent exactly.
- Cons: marker lookup, message text and the Inbox call are copied per agent and drift apart.

### Option B: Skills post the notice themselves
- Pros: no hooks at all.
- Cons: impossible: the agent is blocked by the prompt, so no skill runs while it waits.

### Option C: One hook core, one thin hook adapter per agent
- Pros: a new agent is one adapter; the core and the skills never change; the core is tested once.
- Cons: one more call between the agent and the Inbox; adapters in other languages (OpenCode TS)
  spawn python3.

```mermaid
flowchart LR
  A1[agent event] --> AD[hook adapter] -->|folder + message| C[hook core] --> I[Inbox]
```
*Option C: only the adapter knows the agent.*

## Outcome

Option C. The **Hook core** (`hooks/terminal_notice.py`, python3, already required by the commit
scripts) takes a folder and a message, finds the thread from the marker and posts the notice. It
knows no agent. Each **Hook adapter** turns one agent's "waiting for you" event into that call:

```mermaid
flowchart LR
  CC[Claude Code: Notification] --> C
  CX[Codex: PermissionRequest] --> C
  OC[OpenCode: permission.asked, 1.x and 2.x] --> C
  NX[next agent] -.->|one new adapter| C
  S[skills] -->|write only| M[marker file] --> C
  C[hook core] --> I[Inbox thread]
```
*Agents plug in through adapters; skills only write the marker and never change for a new agent.*

Rules:
- Skills never name an agent's hook. Their only contract is the marker file.
- Each agent registers its adapter in its own plugin file, so two agents never share one hooks
  file (Codex reads `hooks/hooks.json` by default; sharing it would post twice in Claude Code).
- An adapter holds no thread or Inbox logic.

## Consequences

- Technical: `terminal_notice.py` gets an agent-neutral entry (folder + message); Claude's JSON
  becomes its adapter. Codex gets its own hooks file named in `.codex-plugin/plugin.json`, and
  `scripts/check_skills.py` allows `hooks` there. `opencode.ts` subscribes to `permission.asked`.
- Product: Codex users trust the hook once in `/hooks`. Where the Codex CLI ignores plugin hooks,
  `setup-floatman-skills` writes it into `~/.codex/hooks.json`.
- Security: no new access; the adapter passes the agent's tool name and description to the Inbox,
  as the Claude hook already passes its prompt text.
- Follow-up: tickets of story `platform-neutral-hooks`.
