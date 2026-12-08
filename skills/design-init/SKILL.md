---
name: design-init
description: Bootstrap the repo's design/ folder - brand guide, tokens.json and an OpenPencil file (design/<name>.op) with the tokens as variables - from a short interview, kept as local files. Use for /floatman:design-init, or when init-project sets up a project with a UI.
---

# Design init

Templates: [templates/](templates/).
`design/` sits under the repo's floatman folder: [tickets.md, Floatman folder](../ticket-pick/reference/tickets.md#floatman-folder).

**Input:** a repo set up by init-project (root `AGENTS.md` with a Design section), OpenPencil
installed (`op` CLI).
**Leaves:** `design/README.md`, `design/tokens.json` and `design/<name>.op`, changes staged, nothing committed.

## Steps

1. **Scaffold.** Never overwrite an existing file, except the one-line `design/README.md` stub
   init-project leaves. Create:
   - `design/README.md` from `templates/design-README.md`, `{{design}}` filled with the
     `design/` path from the repo root (e.g. `floatman/design`).
   - `design/tokens.json` from `templates/tokens.json`.
   - `design/assets/` with a `.gitkeep`.
2. **Interview** with AskUserQuestion, one round, short answers:
   - Product in one sentence, and who uses it.
   - Surfaces (web, mobile, desktop, extension, CLI).
   - Voice: three adjectives.
   - Two or three things the product is NOT.
   - Brand colors (hex) or a mood to derive them from.

   Fill the README sections and the `tokens.json` color tokens from the answers. Keep it short:
   the user refines it later. Mark unknowns `TBD`, never invent brand facts.
3. **OpenPencil file.** `<name>` is the repo name.
   - `op status` fails: tell the user to start OpenPencil (`op start`) and wait for it.
   - Pages: `Tokens`, `Components`, `Scratch` (`op add_page`, `op rename_page`).
   - Variables: one per token in `tokens.json`, aliases resolved (`op set_variables`).
   - `op save_document filePath=design/<name>.op`.
   Local only: never create the design system in Claude or upload it (no Artifact tool, no `/design-sync`).
4. **End.** Stage only the files this skill created or edited. Called from init-project: return to
   it. Otherwise run `floatman:commit` (it asks yes or no).

End with: files created, and the open command `op start --file design/<name>.op`.
