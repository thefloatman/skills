# markdown driver

Operations and rules: [design-tools.md](../design-tools.md). `Design tool: markdown`.

Text wireframes in the ticket's `product.md`. Low cost, no tools, reviewed with the spec.

| Operation | How |
|---|---|
| **ready** | Always. |
| **setup** | Nothing beyond `design/tokens.json`. Reusable components: a `## Components` list in `design/README.md`, one line each. |
| **design** | In `product.md`, a `## Screens` section. Per screen or state: `### <flow> / <state>`, then a fenced `text` block, at most 60 columns and 25 lines, boxes drawn with `+ - |`. Mark each element with its component and token in brackets: `[Button primary: color.accent]`. Mobile only where it differs from web. |
| **export** | Nothing: the user reviews `product.md`. |
| **link** | `**Design:** product.md, Screens` |

## AGENTS.md block

```markdown
Design tool: markdown

- UI tickets get text wireframes in `product.md`, `## Screens`: one fenced `text` block per
  screen or state, elements marked `[component: token]` from `{{fm}}design/tokens.json`.
- Reusable components are listed in `{{fm}}design/README.md`, `## Components`.
```
