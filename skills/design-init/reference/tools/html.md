# html driver

Operations and rules: [design-tools.md](../design-tools.md). `Design tool: html`.

Static HTML mockups on the tokens as CSS variables. No tools to install; open them in any browser.

| Operation | How |
|---|---|
| **ready** | Always. |
| **setup** | Write `design/tokens.css` from `design/tokens.json`: one `:root` block, one `--<group>-<name>: <value>;` per token (`--color-accent`), aliases resolved. Write `design/components.html`: the reusable components, each in a `<section id="<component>">`. Regenerate `tokens.css` whenever `tokens.json` changes. |
| **design** | Folder `design/screens/TICKET<NNN>-<id>-<slug>/`, one file per screen or state: `<flow>-<state>.html` (kebab-case). Each file: `<link rel="stylesheet" href="../../tokens.css">`, styles in one `<style>` that uses only `var(--...)`, markup copied from `components.html`, a `<title>` of `<flow> / <state>`. Web at 1280 px wide, mobile in a 390×844 box. No scripts, no external fonts or images unless the brand guide names them (then from `design/assets/`). |
| **export** | The screen files, reviewed as they are (docs-review takes `.html`). |
| **link** | `**Design:** design/screens/TICKET<NNN>-<id>-<slug>/` |

A new reusable component: add it to `components.html` and say so in `design/README.md`.

## AGENTS.md block

```markdown
Design tool: html

- Tokens as CSS variables in `{{fm}}design/tokens.css`, generated from `{{fm}}design/tokens.json`;
  regenerate it when the tokens change. Reusable components: `{{fm}}design/components.html`.
- UI tickets get static mockups in `{{fm}}design/screens/TICKET<NNN>-<ticket-id>-<slug>/`, one
  file per screen or state, styled only with `var(--...)`. Open them in a browser.
```
