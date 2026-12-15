# Product Spec: Terminal notice on every agent

**Ticket:** story `platform-neutral-hooks` (split with pm-ticket-split)
**Status:** Approved
**Date:** December 15, 2026
**Authors:** thefloatman, Claude
**Related:** [ADR003](../../DR/20261215-ADR003-hook-adapters.md), [native-install spec](../native-install/product.md), `hooks/terminal_notice.py`, `opencode.ts`

---

## Problem

While flow or a loop runs, the user follows it in the Plannotator Inbox. When the agent stops at a
permission prompt in the terminal, only Claude Code users get a **Terminal notice** on the Inbox
thread. Codex and OpenCode users see nothing and wait on a run that is waiting on them. And each new
agent would today need its own hook built from scratch.

## Users & Goals

- **Codex user:** gets a terminal notice on the flow's thread when Codex asks for approval.
- **OpenCode user (1.x or 2.x):** the same when OpenCode asks for permission.
- **Maintainer (thefloatman):** adds the next agent (Gemini CLI, Pi, Antigravity) with one
  **Hook adapter**, never touching skills or the **Hook core**.

## Scope

- In:
  - Hook core: `hooks/terminal_notice.py` takes a folder and a message, agent-neutral; its tests
    stay.
  - Claude Code adapter: today's `Notification` hook, same behaviour, through the core.
  - Codex adapter: `PermissionRequest` hook in the Codex plugin, its own hooks file. Message from
    the tool name plus its description or command.
  - Codex fallback: if the Codex CLI ignores plugin hooks, `setup-floatman-skills` writes the hook
    into `~/.codex/hooks.json` (and `upgrade-floatman-skills` keeps it current).
  - OpenCode adapter in `opencode.ts`: `permission.asked` on 1.x and 2.x; folder from the plugin.
  - `scripts/check_skills.py` allows `hooks` in the Codex manifest; README and `shared/ask.md` say
    the notice works on Claude Code, Codex and OpenCode.
- Out:
  - Gemini CLI, Pi, Antigravity, Cursor adapters (later, one adapter each).
  - The `eng-reviewer` subagent on other agents.
  - Answering the prompt from the Inbox: the notice only sends the user to the terminal.
  - Any skill change.

## User Flows

```mermaid
flowchart LR
  F[flow running, marker written] -->|agent needs approval| P[prompt in terminal]
  P --> A{agent}
  A -->|Claude Code: Notification| C[hook core]
  A -->|Codex: PermissionRequest| C
  A -->|OpenCode: permission.asked| C
  C -->|marker found| N[terminal notice on the flow's thread]
  C -.->|no marker| X[nothing posted]
  N -->|user goes to terminal| P2[user answers prompt, run goes on]
```
*Every agent reaches the same core; only a running flow or loop (marker present) gets a notice.*

## Requirements

1. The hook core posts the notice given only a folder and a message; it never reads an
   agent-specific field.
2. With no marker, or any failure, no adapter posts anything and the prompt is never blocked or
   delayed past the hook timeout.
3. Claude Code behaves as today: same events, same notice text.
4. In Codex, a `PermissionRequest` during a flow posts one notice naming the tool; the approval
   prompt still shows.
5. In OpenCode 1.x and 2.x, `permission.asked` during a flow posts one notice; the permission
   prompt still shows.
6. No agent posts twice for one prompt.
7. A Codex install whose CLI ignores plugin hooks gets the hook from `setup-floatman-skills`.
   Not needed: the Codex CLI runs plugin hooks (TICKET013).
8. No skill's steps change for a new agent: only install tooling (`setup-floatman-skills`,
   `upgrade-floatman-skills`) and wording in shared docs may change.

## Acceptance Criteria

- Given flow is running in Codex (marker present), when Codex asks to approve a command, then one
  terminal notice naming the tool appears on the flow's thread and the approval prompt still shows.
- Given flow is running in OpenCode 1.x or 2.x, when OpenCode asks for permission, then one
  terminal notice appears on the flow's thread.
- Given flow is running in Claude Code, when a permission prompt shows, then exactly one notice
  appears, as before.
- Given no marker file, when any agent asks for approval, then nothing is posted.
- Given Plannotator is not installed, when any adapter fires, then the prompt shows normally.
- (Not needed, TICKET013: the Codex CLI runs plugin hooks.) Given a Codex CLI that ignores plugin hooks, when the user runs `setup-floatman-skills`, then
  `~/.codex/hooks.json` holds the floatman hook and the next approval posts a notice.

## Open Questions

- Answered (TICKET013): the Codex CLI runs plugin hooks (shared loader in codex-rs
  `core-plugins/src/loader.rs`; trust once in `/hooks`), so no fallback ships.
- Answered (TICKET013): OpenCode 2.4.5 is tested by hand (HOOK-006); `opencode.ts` serves 1.x and 2.x.

## Terms

- **Terminal notice**, **Hook core**, **Hook adapter**: added to `docs/GLOSSARY.md`.
