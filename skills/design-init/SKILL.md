---
name: design-init
description: Bootstrap the repo's design/ folder (brand guide, tokens, components, UI kits) from a short interview, kept as local files that a static web server shows. Use for /floatman:design-init, or when init-project sets up a project with a UI.
---

# Design init

Templates: [templates/](templates/).

**Input:** a repo set up by init-project (root `AGENTS.md` with a Design section).
**Leaves:** `design/` filled with a first brand guide, tokens and CSS, changes staged, nothing committed.

## Steps

1. **Scaffold.** Never overwrite an existing file. Create:
   - `design/README.md` from `templates/design-README.md`.
   - `design/tokens.json` from `templates/tokens.json`.
   - `design/serve.py` and `design/index.html` from `templates/`: the local server (127.0.0.1, live
     `/manifest.json`) and the design-system start page (brand guide, tokens, components, UI kits, mockups).
   - `design/components/`, `design/ui_kits/`, `design/assets/`, `design/mockups/`, each with a `.gitkeep`.
2. **Interview** with AskUserQuestion, one round, short answers:
   - Product in one sentence, and who uses it.
   - Surfaces (web, mobile, desktop, extension, CLI).
   - Voice: three adjectives.
   - Two or three things the product is NOT.
   - Brand colors (hex) or a mood to derive them from.

   Fill the README sections and the `tokens.json` color tokens from the answers. Keep it short:
   the user refines it later. Mark unknowns `TBD`, never invent brand facts.
3. **CSS.** Write `design/tokens.css`: one CSS variable per token in `tokens.json`
   (`--<name>: <value>;` under `:root`, aliases as `var(--<other>)`), and `design/components/bundle.css`
   with the base type styles. Pages under `design/` link both relatively, so
   `python3 design/serve.py --open` shows them on the start page.
   Local only: never create the design system in Claude or upload it (no Artifact tool, no `/design-sync`).
4. **End.** Stage only the files this skill created or edited. Called from init-project: return to
   it. Otherwise ask the user to run `/floatman:commit`.

End with: files created, and the view command `python3 design/serve.py --open`.
