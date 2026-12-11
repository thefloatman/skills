# Tech Spec: <Title>

**Ticket:** <ticket ID>
**Status:** Draft | Approved | Shipped
**Date:** <Month D, YYYY>
**Authors:** <names>
**Product Spec:** [product.md](product.md)
**Related:** <DRs, other ticket IDs>

---

## Summary

What will be built, in a few sentences.

## Design

Components touched (cli, backend, frontend) and how they change. Major technology choices
go in a DR; link it here.

<!-- Diagram rules: /floatman:docs-visuals. Real names as labels; mark changed nodes :::changed. -->
```mermaid
flowchart LR
  A[<component>] --> B[<component>]:::changed
  B --> C[<component>]
  classDef changed stroke-width:3px
```
*<Components touched and how they connect.>*

```mermaid
sequenceDiagram
  participant A as <component>
  participant B as <component>
  A->>B: <request>
  B-->>A: <response>
```
*<The request or data flow across components.>*

## Data & API Changes

Schemas, endpoints, file formats, config. Schema change: add an `erDiagram`; state machine:
a `stateDiagram-v2`.

## Error Handling

Failure modes and how each is handled.

## Testing Plan

Unit, integration and manual checks.

## Rollout & Risks

Migration steps, rollback, known risks.

## Open Questions

Unresolved points and who decides them.
