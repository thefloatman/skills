# E2E tests

For a user flow from start to end, through the running app, as the user sees it. Only a crucial
flow's main path (a P1 case), one test per flow; the rest stay at lower levels. Dependency
level: high (full stack); its case's `Needs:` says so.

- **Where:** the repo's e2e folder (`e2e/`, `tests/e2e/`). Name the file after the flow file.
- **Command:** the `e2e` row of `## Quality Assurance` in `AGENTS.md`, with how to start the app.
- **Start the app** with the repo's own command, using **run-long**; wait for its health URL or
  port, never a fixed sleep.
- **Find elements** as the user does: role and label, then text, then a `data-testid` the repo
  already uses. Never CSS paths or indexes.
- **Wait for state,** not time: the framework's auto-wait or an expected element.
- **Data:** a seeded test user and data per test, created through the API or a fixture, not by
  clicking through other flows.
- **Headless** in the command; screenshots or traces only on failure.
- **Setup:** detect the framework (`playwright.config.*`, `cypress.config.*`, Detox, Maestro,
  `integration_test/` for Flutter). None: propose one for the platform (web: Playwright) with the
  install command and ask per [ask.md](../ask.md) before adding it; the choice is a QDR. Then add
  its row to `## Quality Assurance`.
