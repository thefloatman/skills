# Integration tests

For behavior across a real boundary: the code with its database, an HTTP API, a queue, another
component.

Covers service communication, database queries and contract checks. Dependency level: low (a
test container or a local database); its case's `Needs:` names each one.

- **Where:** the repo's integration folder (`tests/integration/`, `*_integration_test.go`, or a
  tag). None yet: `tests/integration/` in the component.
- **Command:** the `integration` row of `## Quality Assurance` in `AGENTS.md`.
- **Real where it is ours:** a real database or service in a container or test instance, started
  by the test setup the repo already has (compose file, testcontainers, fixtures).
- **Fake only third parties** you do not run (payment provider, email): a stub server or recorded
  response, never a live account.
- **Outside tools with no stub** (an AI CLI, a hosted API) that fail on network, quota or sign-in:
  a manual check (implement step 3), never a new container to force them.
- **Data:** each test creates the data it needs and cleans it up; no order between tests.
- **Assert at the boundary:** the API response, the row written, the message sent.
- **Setup:** nothing to start the dependency: propose the smallest one (a compose service or
  testcontainers) and ask before adding it.
