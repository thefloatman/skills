# openpencil driver

Operations and rules: [design-tools.md](../design-tools.md). `Design tool: openpencil`.

A local `.op` file, driven with the `op` CLI while the OpenPencil app runs. `<name>` is the repo name.
Load the `openpencil-skill:openpencil-design` skill before **setup** or **design**.
Read the design with `op read_nodes` and `op get_screenshot`, never by reading the `.op` file.

| Operation | How |
|---|---|
| **ready** | `op status`. `op` not found: tell the user to install OpenPencil and its `op` CLI. Not running: tell the user to start it (`op start --file design/<name>.op`, or `op start` before the file exists) and wait. |
| **setup** | Pages `Tokens`, `Components`, `Scratch` (`op add_page`, `op rename_page`). One variable per token in `tokens.json`, aliases resolved (`op set_variables`). `op save_document filePath=design/<name>.op`. |
| **design** | Page `Ticket / TICKET<NNN> <id> <slug>` (create it if missing). One top-level frame per screen or state, named `<flow> / <state>`. Copies of the `Components` page components and the file's token variables, not look-alikes. Save the file. |
| **export** | PNGs. Run each command as its own Bash call, exactly in this shape, so the command safety check can verify it (no `rm` globs, `mv` loops, `$(...)`, `cd … &&` or `;` chains): 1. `python3 <design-review-dir>/scripts/frames.py clear <dir>` (removes an earlier round's PNGs). 2. `op export-frames --page <page-id> --output-dir <dir> --format png` (`<page-id>` from `op page list`). 3. `python3 <design-review-dir>/scripts/frames.py rename <dir>` (`<NN>-<frame name>.png` becomes `<NN>-<kebab-case>.png`). |
| **link** | `**Design:** design/<name>.op, page \`Ticket / TICKET<NNN> <id> <slug>\`` |

After approval: a new reusable component goes on the `Components` page and in `design/README.md`.
Clear the `Scratch` page and save before committing.

## AGENTS.md block

```markdown
Design tool: openpencil

- Design source: `{{fm}}design/<name>.op` (OpenPencil) plus `{{fm}}design/tokens.json`.
- Drive OpenPencil with the `op` CLI (the app must be running). Read the design with `op read_nodes`
  and `op get_screenshot`, never by reading the `.op` file.
- UI tickets get a `Ticket / TICKET<NNN> <ticket-id> <slug>` page. Clear the `Scratch` page before committing.
```
