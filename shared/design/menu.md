# Design tool menu

Used by design-init and pm-upgrade-project to set up a project's design tool.
Operations and rules: [design-tools.md](design-tools.md).

## Which tool
- Repo `AGENTS.md`, section `## Design`, line `Design tool: <name>`, and for a design tool through
  MCP also `Design mode: claude-designs | human-designs`.
- No such line, but `design/*.op` exists: `openpencil`, mode `claude-designs` (repos set up before
  the line existed). No line and no `.op`: tell the user to run `/floatman:design-init` and stop.
- `none`: the project has no UI. Design skills say so and stop.
- Drivers: `code` -> [code.md](code.md), `markdown` -> [markdown.md](markdown.md),
  `html` -> [html.md](html.md), `openpencil` -> [openpencil.md](openpencil.md),
  `figma`, `penpot` or any other MCP design tool -> [mcp.md](mcp.md).
- A line `Design driver: <path>` (a repo file) wins over the table: the repo's own driver, for a
  tool floatman does not cover. It follows the same operations and has its own AGENTS.md block.

## Menu
design-init asks with this menu, in this order: cheapest in tokens first. Name the cost and what
each needs; never mark one as recommended. The user picks.

| Option | `Design tool:` | Extra tokens per UI ticket | Needs |
|---|---|---|---|
| A. Build in code | `code` | About none: no design step, the code is the design | Nothing |
| B. Markdown wireframes | `markdown` | Low: a text sketch per screen in `product.md` | Nothing |
| C. HTML mockups | `html` | Medium: a page per screen, then the screen again in code | Nothing (a browser to look) |
| D. Design tool through MCP | `openpencil`, `figma`, `penpot`, ... | High: tool schemas in context, many calls, screenshots | The tool and its MCP server or CLI |

D picked: ask which tool, then the mode.
- Tool: list OpenPencil, Figma, Penpot, each marked found or not found in this session:
  OpenPencil `command -v op`; the others when **load-mcp** `<name>`
  (`harness.md`) finds their MCP tools.
  Not found: say what to install or connect (the driver's **ready**), and let the user pick another option.
- Mode: `claude-designs` (Claude draws the screens, the user approves them) or `human-designs`
  (the user designs, Claude reads the design, checks it against the tokens and links it).
  `claude-designs` costs more. A tool whose MCP tools cannot write the canvas: `human-designs` only.
- A cloud tool (Figma, hosted Penpot): say the designs live in that service's cloud before the user confirms.
- Always say, with option D: "External tools may not be 100% compatible with the floatman flow,
  especially with custom tooling or MCP servers other than the ones named here. If something does
  not fit, raise an issue at https://github.com/thefloatman/floatman-skills/issues, or write your
  own driver (start from the plugin's `shared/design/mcp.md`, keep it in
  the repo and set `Design driver: <path>` in `AGENTS.md`)."
