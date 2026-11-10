---
name: design-init
description: Bootstrap the repo's design/ folder (brand guide, tokens, components, UI kits) from a short interview and link it to a Claude design system. Use for /floatman:design-init, or when init-project sets up a project with a UI.
---

# Design init

Templates: [templates/](templates/).

**Input:** a repo set up by init-project (root `AGENTS.md` with a Design section).
**Leaves:** `design/` filled with a first brand guide, its design-system URL recorded in
`design/README.md` and `AGENTS.md`, changes staged, nothing committed.

## Steps

1. **Scaffold.** Never overwrite an existing file. Create:
   - `design/README.md` from `templates/design-README.md`.
   - `design/tokens.json` from `templates/tokens.json`.
   - `design/components/`, `design/ui_kits/`, `design/assets/`, each with a `.gitkeep`.
   - `design/README.md` already has a `Design system:` URL: skip to step 4.
2. **Interview** with AskUserQuestion, one round, short answers:
   - Product in one sentence, and who uses it.
   - Surfaces (web, mobile, desktop, extension, CLI).
   - Voice: three adjectives.
   - Two or three things the product is NOT.
   - Brand colors (hex) or a mood to derive them from.

   Fill the README sections and the `tokens.json` color tokens from the answers. Keep it short:
   the user refines it later. Mark unknowns `TBD`, never invent brand facts.
3. **Create the Claude design system.**
   - Artifact tool `action: "quickstart"`, `intent: "other"`. Start from the Design System type it
     lists, built from `design/README.md` and `design/tokens.json`.
   - No Design System type offered: say so, leave `Design system: none yet`, and go to step 4.
   - Write the URL into `design/README.md` (`Design system: <url>`) and into the `AGENTS.md`
     Design section (replace `none yet`).
4. **Sync.** Tell the user to run `/design-sync` to push `design/components` to the design-system
   project or pull from it. Do not call DesignSync yourself: that flow is user-started.
5. **End.** Stage only the files this skill created or edited. Called from init-project: return to
   it. Otherwise ask the user to run `/floatman:commit`.

End with: files created, design-system URL (or why there is none), next step `/design-sync`.
