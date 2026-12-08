# Harness capabilities

floatman runs in any coding agent that reads skills: Claude Code, Codex, OpenCode and others. The
skills name a capability in **bold**; this file says how to do it with the tool you have, and what
to do without it. Check which tools you have; never guess which harness you are in.
Asking the user: [ask.md](ask.md). Reviews: [doc-review](../../doc-review/SKILL.md).

## Capabilities

| Capability | You have the tool | Otherwise |
|---|---|---|
| **delegate-read** | A subagent tool: spawn one read-only subagent per focus, all in one turn so they run in parallel. Type: a read-only or explore type if listed, else a general one told never to edit, write, commit or run anything that changes state. Model: the one the skill names when the tool takes a model (below); else the default. | Do each focus yourself, one after another, read-only. Keep only the summary each focus would return. |
| **run-long** | Background commands: run it in the background with a long timeout (Claude Code: `run_in_background: true`, `timeout: 7200000`), go on, read its output when it ends. | Run it in the foreground with the longest timeout you have; tell the user it waits for them. |
| **open-browser** | A browser pane tool (Claude Code desktop: `preview_start`): open the URL there, beside the chat. | Give the URL in the chat. |
| **load-mcp** | Deferred MCP tools (Claude Code: ToolSearch `<server name>`): load them first. | They are listed already: use them. None listed: the server is not connected; say so. |

**Models.** Skills name Claude models by tier: `haiku` is the cheapest fast model, `sonnet` the
mid-tier one. Another harness: use its matching tier, or the default when it has no choice.

## Terms

- `<scratchpad>`: the scratch directory the harness gives this session. None:
  `<git-dir>/floatman/tmp/` (`git rev-parse --absolute-git-dir`), inside `.git` so never committed.
- `$ARGUMENTS` not filled in: it means the text the user gave with the request.
- `floatman:<name>` and `/floatman:<name>`: the floatman skill `<name>` (plain `<name>` where the
  harness has no plugin namespace). Run it the way the harness runs skills; it cannot: read that
  skill's `SKILL.md` and follow it.
- `flow`, `ticket-loop`, `init-project`, `refresh-project`: run only when the user asks for them.
- "Claude", "as Claude": the agent running the skill, whatever its model.

## Scripts

`commit/scripts/trailers.py` reads the session through one reader per harness. Claude Code has a
reader; any other harness gets `AI-Harness: unknown` and no model, session or tool trailers (with
`warning:` lines). The transcript note (`ai_log_note.py`) needs a reader's transcript and skips
otherwise. A new harness: add a reader there, never type trailer values by hand.
