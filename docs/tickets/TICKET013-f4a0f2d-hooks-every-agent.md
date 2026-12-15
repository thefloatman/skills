---
id: f4a0f2d
title: TICKET013 - skills: terminal notice on every agent
status: closed
labels: [type:feature, subset:engineering, story:platform-neutral-hooks, skills]
created: 2026-12-15
---
As a Codex or OpenCode user running flow, I want a terminal notice on the flow's Inbox thread when the agent waits for my approval, so that I don't wait on a run that waits on me; and as the maintainer, I want each agent to plug in through one hook adapter, so that a new agent never changes skills.

Acceptance:
- Given flow is running in Codex (marker present), When Codex asks to approve a command, Then one terminal notice naming the tool appears on the flow's thread and the approval prompt still shows.
- Given flow is running in OpenCode 1.x or 2.x, When OpenCode asks for permission, Then one terminal notice appears on the flow's thread.
- Given flow is running in Claude Code, When a permission prompt shows, Then exactly one notice appears, as before.
- Given no marker file, When any agent asks for approval, Then nothing is posted.
- Given Plannotator is not installed, When any adapter fires, Then the prompt shows normally.
- Given a Codex CLI that ignores plugin hooks, When the user runs `setup-floatman-skills`, Then `~/.codex/hooks.json` holds the floatman hook and the next approval posts a notice.

Technical notes:
- Spec: [docs/specs/platform-neutral-hooks/product.md](../specs/platform-neutral-hooks/product.md); decision: [ADR003](../DR/20261215-ADR003-hook-adapters.md).
- Hook core: `hooks/terminal_notice.py` takes a folder and a message; Claude's `Notification` JSON becomes its first adapter (`hooks/hooks.json`, behaviour unchanged).
- Codex: `PermissionRequest` in its own hooks file named in `.codex-plugin/plugin.json` (Codex reads `hooks/hooks.json` by default: never share it, or Claude posts twice). `scripts/check_skills.py` (`ins_001`) allows `hooks` for Codex. First answer in writing: does the Codex CLI run plugin hooks? Only if no: the `~/.codex/hooks.json` fallback in `setup-floatman-skills` and `upgrade-floatman-skills`, never added twice.
- OpenCode: `permission.asked` in `opencode.ts`, 1.x (`event` hook, `directory`) and 2.x (`ctx.event.subscribe()`, `ctx.location.directory`); spawn python3 without `$` on 2.x.
- Docs: reword spec requirement 8 to "No skill's steps change for a new agent: only install tooling (`setup-floatman-skills`, `upgrade-floatman-skills`) and wording in shared docs may change" (approved in the split); `shared/ask.md` names the hook without Claude-only wording; README says the notice works on Claude Code, Codex (one-time `/hooks` trust) and OpenCode.

## Comments

### 2026-12-15 claude
Codex CLI answer: yes, the CLI runs plugin hooks. The loader is shared core
(`codex-rs/core-plugins/src/loader.rs:1194-1260`), and the hooks docs say "In the CLI, open /hooks"
to trust them. The `~/.codex/hooks.json` fallback is not built.

### 2026-12-15 claude
Landed on main in the squash commit "hooks: terminal notice on Codex and OpenCode".
