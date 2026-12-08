# MCP design tool driver

Operations and rules: [design-tools.md](../design-tools.md). `Design tool: figma`, `penpot`, or
another design tool reached through an MCP server.

The tool's MCP server is the only way in: the claude.ai connector (e.g. `mcp__claude_ai_Figma__*`)
or a server the user added. Tool names differ per server and change over time: find them in the
harness's MCP tool list (Claude Code: ToolSearch `<tool name>`) and use the closest match for each step. Never use the tool's REST API or
a browser instead.

## Modes
- `claude-designs`: Claude draws the screens. Needs MCP tools that create frames or nodes.
- `human-designs`: the user draws them; Claude reads, checks and links them. Needs read tools only.
- A **ready** check that finds no write tools while the mode is `claude-designs`: say so, and ask
  to switch to `human-designs` or stop.

| Operation | How |
|---|---|
| **ready** | Look up the tool's MCP tools (above). None: tell the user to add the tool's MCP server (or claude.ai connector), and stop. Only `authenticate` listed: run it, give the user its link, wait until they sign in, load the tools again. Failed to connect: tell the user and stop. Then name the read and write tools found. |
| **setup** | Ask for the file URL; it goes in the AGENTS.md block. `claude-designs` with variable tools: one variable per token in `tokens.json`, pages `Components` and `Scratch`. Otherwise: tell the user to create the variables, and point them at `design/tokens.json`. |
| **design** | `claude-designs`: page `Ticket / TICKET<NNN> <id> <slug>`, one frame per screen or state, named `<flow> / <state>`, built from the file's components and variables. `human-designs`: ask the user for the link to the ticket's page or frames, read them, and list what breaks the rules (raw colors, missing states, look-alike components) for the user to fix before review. |
| **export** | PNGs: a screenshot or image-export tool per frame, saved as `<dir>/<NN>-<kebab-case frame name>.png`. No such tool: no PNGs; the user reviews in the tool itself (link plus frame list), and design-review asks the verdict per ask.md. |
| **link** | `**Design:** <URL of the ticket's page or frame>` |

The designs live in that service (its cloud, or the user's own server for self-hosted Penpot).

## AGENTS.md block

```markdown
Design tool: <figma | penpot | ...>
Design mode: <claude-designs | human-designs>
Design file: <URL>

- Reached only through the tool's MCP server; designs stay in that tool.
- Tokens: `{{fm}}design/tokens.json`, mirrored as the file's variables.
- UI tickets get a `Ticket / TICKET<NNN> <ticket-id> <slug>` page, linked as `**Design:**` in `product.md`.
```
