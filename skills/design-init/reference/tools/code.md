# code driver

Operations and rules: [design-tools.md](../design-tools.md). `Design tool: code`.

No mockups. The screens are designed in the code by ticket-implement and checked in the running
app at ticket-review. Cheapest option: nothing is drawn twice.

| Operation | How |
|---|---|
| **ready** | Always. |
| **setup** | Nothing beyond `design/tokens.json`. Tell the user where the tokens should reach the code (Tailwind theme, CSS variables, theme file); never change code in design-init. |
| **design** | In `product.md`, a `## Screens` section: one line per screen or state, `<flow> / <state>`: what it shows and its main components. No drawings. |
| **export** | Nothing. The screens are approved with `product.md` in ticket-plan's doc review. |
| **link** | `**Design:** in code; screens in product.md, Screens` |

## AGENTS.md block

```markdown
Design tool: code

- No mockups: UI tickets list their screens in `product.md`, `## Screens`, and are designed in
  the code with the tokens from `{{fm}}design/tokens.json`.
- ticket-review: check the screens in the running app before approving.
```
