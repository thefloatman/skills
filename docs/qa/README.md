# Test Repository

The source of truth for what the product must do. Manual testers run these cases; automated tests
point back to them by case ID. Code changes fast; this changes with it, in the same branch.

## Layout

```
docs/qa/
  README.md            this index
  TEMPLATE-flow.md     copy for a new flow file
  <feature>/           a stable area of the product (checkout, auth)
    <flow>.md          one path a user takes through it, as test cases
```

## Rules

- One folder per feature, one file per user flow. A use case is one test case in a flow file.
- Case ID: `<KEY>-<NNN>`, `<KEY>` from the table below. Next number: the highest in that feature
  plus 1. Never reused, never renumbered.
- Behavior removed: set the case to `deprecated`, never delete it.
- `Automated:` is `pending` (to build), `manual` (a person runs it, with why), or
  `<test file>::<test name>`. The test name starts with the case ID.
- Lowest level that proves the behavior: unit for logic, integration across a boundary (database,
  API, another component), e2e for the main path of each flow.
- Write and change cases with `floatman:qa-test-cases`; automate them with `floatman:qa-test-build`.

## Features

| Feature | Key | Flows |
|---------|-----|-------|
| implement | IMP | [build-a-plan](implement/build-a-plan.md) |
| evals | EVL | [run-cases](evals/run-cases.md) |
