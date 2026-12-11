# Design tools for the design skills

The design skills name the operations below. The repo's design tool driver says how to run each one.
design-init copies this file and the chosen driver into the project's `docs/floatman/`.

## Operations

| Operation | Result |
|---|---|
| **ready** | The tool works in this session. Fails: say what to start, install or connect, and stop. |
| **setup** | The tokens from `design/tokens.json` in the tool, and a home for reusable components. Run by design-init. |
| **design** | The ticket's screens: one per screen or state `product.md` names (loading, empty, error), named `<flow> / <state>`. |
| **export** | What the user reviews: PNGs in `<dir>` (design-review builds a review page), files reviewed as they are, or nothing (reviewed with `product.md`). |
| **link** | The `**Design:**` value for `product.md` and the ticket comment. |

Each driver also has an **AGENTS.md block**: design-init writes it under `## Design`.

## Rules for every tool
- Tokens only: colors, type, spacing and radius come from `design/tokens.json` (as the tool's
  variables, CSS variables or token names), never raw hex.
- Follow `design/README.md`: voice, casing, colors, what the product is NOT. Text contrast 4.5:1.
- Web and mobile where both apply (mobile 390×844).
- Designs stay where the chosen tool keeps them. Never copy them anywhere else: no Artifact tool,
  no Claude Design, no `/design-sync`, no upload to another service.
- Changing the tool never deletes the old designs: links in older `product.md` files stay valid.
