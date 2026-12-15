# Review criteria

Two read-only reviewer subagents, each covering two criteria. Each gets the same inputs and returns only JSON.
Fewer reviewers cost fewer tokens: every subagent starts by loading the whole session context again, and it reloads that context on every turn.

## Inputs (every reviewer)

- The diff: inline in the prompt when it is under ~1500 lines, else the diff file path
  (`<scratchpad>/review/round.diff` or the fix diff).
- The ticket's acceptance criteria and the approved plan's Goal, Approach and Out of scope only.
  Never the full plan.
- The repo root, to read the code around the diff. Read-only: never edit, write, commit or run
  anything that changes state.
- "Read only the files and lines the diff touches, plus their direct callers and tests.
  Budget: at most 8 tool calls." Shell use: `git diff`, `git log`, `git show`, `grep`, `ls` only.
- Without subagents (harness.md, **delegate-read**) you are the reviewer: follow these same rules.

## Output (every reviewer)

A JSON array, nothing else. `[]` when there is nothing to report.

```json
[{"criterion": "correctness", "filePath": "src/app.py", "line": 42, "severity": "high",
  "problem": "Off-by-one: last item skipped", "fix": "Use <= in the loop bound"}]
```

- `criterion`: the criterion this finding belongs to, from the table below.
- `filePath`: repo-relative, as in the diff. `line`: new-file line, or `null` for a whole file.
- `severity`: `high` (wrong result, data loss, security hole), `medium` (likely bug, missing test),
  `low` (cleanup).
- Report only what the diff introduces or breaks. Never style nits a formatter would fix.

## Criteria

| Reviewer | Criterion | Model | Ask the reviewer to check |
|---|---|---|---|
| A | `correctness` | `sonnet` | Logic, edge cases (empty, null, limits, errors), callers the change breaks, each acceptance criterion actually met by the code. |
| A | `security` | `sonnet` | Input validation at trust boundaries, injection, secrets in code or logs, auth checks, data that could be lost or exposed. |
| B | `scope` | `haiku` | The change matches the approved plan: nothing extra, nothing missing, no new abstraction, option or dependency the plan did not name. When `ponytail:ponytail-review` is in your available skills, give the reviewer its rules. |
| B | `tests` | `haiku` | Each acceptance criterion has a test that would fail without the change; each case ID in the plan has `Automated:` set to that test in its `docs/qa/` flow file, or is `manual`; tests check behavior, not mocks; no test was weakened or deleted to pass; tests follow the repo's accepted QDRs. Test cost, from the `docs/qa/` flow file of each case the round's tests cover: no test above its case's level; no test that starts more than its case's `Needs:` says (a service, a container, a browser, the full app); e2e only on a **Crucial flow**'s main path, at most one per flow; each new automated case has `Needs:` (a case written before the rule may have none). |

Step 4 (filter vs. intent) runs on the main model and rereads every finding. Reviewer B runs on
`haiku` because a miss or false positive there costs little: step 4 dismisses false positives.
Move B back to `sonnet` if step 4 often dismisses B's findings, or the human review keeps finding
scope or test gaps B missed.
