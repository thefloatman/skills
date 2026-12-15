# Hooks: Terminal notice

**Feature:** hooks (`HOOK`)
**Flow:** while flow or a loop runs, an agent waits for approval in the terminal; its **Hook adapter** calls the **Hook core**, which posts one **Terminal notice** on the flow's Inbox thread
**Related:** [platform-neutral-hooks spec](../../specs/platform-neutral-hooks/product.md), [ADR003](../../DR/20261215-ADR003-hook-adapters.md), TICKET013

```mermaid
flowchart LR
  cc([Claude Code: Notification]) --> core[hook core: folder + message]
  cx([Codex: PermissionRequest]) --> core
  oc([OpenCode: permission.asked]) --> core
  core --> mk{marker file?}
  mk -- yes --> post([one terminal notice on the thread])
  mk -- no --> none([nothing posted])
  core -- Plannotator missing or error --> quiet([prompt shows normally])
```

---

## HOOK-001 The hook core posts the notice from a folder and a message

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET013
- **Automated:** `hooks/terminal_notice.py::self_test HOOK-001`
- **Needs:** none
- **Preconditions:** a git repo whose git dir holds `floatman-inbox-thread`

**Steps**

1. Call the hook core with the repo folder and a message, no agent event.

**Expected**

- The `send_message` call names the marker's thread and carries the message in an `:::action` block.

## HOOK-002 No marker or no Plannotator: nothing posted, prompt not blocked

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET013
- **Automated:** `hooks/terminal_notice.py::self_test HOOK-002`
- **Needs:** none
- **Preconditions:** a git repo without the marker; or `plannotator` not on PATH

**Steps**

1. Run the hook with each adapter's input.

**Expected**

- No marker: no `send_message` call. Plannotator missing or failing: exit 0, nothing on stdout.

## HOOK-003 Claude Code adapter keeps today's notice

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET013
- **Automated:** `hooks/terminal_notice.py::self_test HOOK-003`
- **Needs:** none
- **Preconditions:** a Claude `Notification` event JSON (`message`, `cwd`)

**Steps**

1. Pipe the event to the hook as Claude Code does (`hooks/hooks.json`).

**Expected**

- Same notice text as before TICKET013; a missing `message` falls back to "needs your input".

## HOOK-004 Codex adapter names the tool waiting for approval

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET013
- **Automated:** `hooks/terminal_notice.py::self_test HOOK-004`
- **Needs:** none
- **Preconditions:** a Codex `PermissionRequest` event JSON (`cwd`, `tool_name`, `tool_input`)

**Steps**

1. Pipe the event to the hook with the Codex adapter.

**Expected**

- The message names the tool and Codex's `description` when it has one; never the command, which
  can carry secrets the Inbox would keep.
- Nothing on stdout, so Codex's approval prompt still shows.

## HOOK-005 Each agent registers its own hooks file

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET013
- **Automated:** `scripts/check_skills.py::HOOK-005 each agent registers its own hooks file`
- **Needs:** none
- **Preconditions:** the repo checkout

**Steps**

1. Read `.codex-plugin/plugin.json` `hooks` and `hooks/hooks.json`.

**Expected**

- The Codex manifest names a hooks file inside the plugin, not `hooks/hooks.json`, and it registers
  `PermissionRequest`; `hooks/hooks.json` registers no `PermissionRequest` (Claude Code would post twice).

## HOOK-006 OpenCode posts one notice on a permission request

- **Level:** integration
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET013
- **Automated:** manual (needs a live OpenCode session and the Inbox)
- **Preconditions:** OpenCode 2.x (and 1.x where available) with the floatman plugin; a flow marker in the repo

**Steps**

1. Start a session, ask for an action that needs permission (e.g. a bash command with `ask`).

**Expected**

- One terminal notice per request (same request id: one notice, even if the event repeats), naming
  the permission, never its patterns; the permission prompt still shows.

## HOOK-007 Codex posts one notice on an approval request

- **Level:** integration
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET013
- **Automated:** manual (needs Codex installed and signed in, hook trusted in `/hooks`)
- **Preconditions:** Codex with the floatman plugin, hook trusted once in `/hooks`; a flow marker in the repo

**Steps**

1. Ask Codex for a command that needs approval.

**Expected**

- One terminal notice naming the tool on the marker's thread; the approval prompt still shows.
