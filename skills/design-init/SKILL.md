---
name: design-init
description: Bootstrap or change the repo's design setup - brand guide, tokens.json, and the design tool the user picks from a menu sorted by token cost (build in code, Markdown wireframes, HTML mockups, or a design tool through MCP such as OpenPencil, Figma or Penpot) - from a short interview, kept as local files. Use when the user asks for floatman design-init, or when pm-init-project or pm-upgrade-project sets up a project with a UI.
---

# Design init

Templates: [templates/](templates/).
Design tools, menu and drivers: [design menu](reference/design/menu.md); this skill writes the
[project files](reference/harness.md#project-files) the other design skills read.
Questions and stops: [ask.md](reference/ask.md).
`design/` sits under the repo's floatman folder: [harness.md, Floatman folder](reference/harness.md#floatman-folder).

**Input:** a repo set up by pm-init-project (root `AGENTS.md` with a `## Design` section).
**Leaves:** `design/README.md`, `design/tokens.json`, the tool's setup files, and the tool's block
in `AGENTS.md`, changes staged, nothing committed.

## Steps

1. **Scaffold.** Never overwrite an existing file, except the one-line `design/README.md` stub
   pm-init-project leaves. Create:
   - `design/README.md` from `templates/design-README.md`, `{{design}}` filled with the
     `design/` path from the repo root (e.g. `floatman/design`).
   - `design/tokens.json` from `templates/tokens.json`.
   - `design/assets/` with a `.gitkeep`.
   - Returns: files created.
2. **Interview** per ask.md, one round, short answers. Skip it when `design/README.md`
   is already filled in (not the stub, not the bare template):
   - Product in one sentence, and who uses it.
   - Surfaces (web, mobile, desktop, extension, CLI).
   - Voice: three adjectives.
   - Two or three things the product is NOT.
   - Brand colors (hex) or a mood to derive them from.

   Fill the README sections and the `tokens.json` color tokens from the answers. Keep it short:
   the user refines it later. Mark unknowns `TBD`, never invent brand facts.
3. **Design tool.** An existing `Design tool:` line: ask `Keep <tool>` / `Change`; Keep goes to
   step 4 only if its **setup** is missing. Otherwise ask with the menu in
   [design menu](reference/design/menu.md), in its order, with its cost and needs lines
   and, for option D, its compatibility note. D: ask the tool and the mode as the menu says.
   - Returns: tool, mode (D only).
4. **Set up.** Read the tool's driver in [reference/design/](reference/design/). Run **ready**; it
   fails: show what it said and ask to pick another option or stop. Then **setup**.
   - Copy `reference/design/design-tools.md` to `docs/floatman/design-tools.md` and the driver to
     `docs/floatman/design-driver.md` (replace both on a tool change). Skip both for `none`.
   - Returns: files created or changed in the tool and in `docs/floatman/`.
5. **AGENTS.md.** Under `## Design`, replace `{{design_tool_block}}`, or the earlier tool's block
   (from its `Design tool:` line to the end of its bullets), with the driver's AGENTS.md block,
   placeholders filled (`{{fm}}`, `<name>`, file URL), plus the line
   `Design driver: {{fm}}docs/floatman/design-driver.md` (not for `none`). Show the diff. A tool
   change keeps the old designs where they are.
6. **End.** Stage only the files this skill created or edited. Called from pm-init-project or
   pm-upgrade-project: return to it. Otherwise run `floatman:commit` (it asks yes or no).

End with: design tool and mode, files created, and how to open the designs (the driver's **ready**
command, the folder, or the file URL).
