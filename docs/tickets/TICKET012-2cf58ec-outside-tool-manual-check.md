---
id: 2cf58ec
title: TICKET012 - skills: outside-tool checks fall back to a manual check
status: closed
labels: [type:feature, subset:engineering, story:qa-test-cost, skills]
created: 2026-12-15
---
As the person running implement, I want a check that fails because of an outside tool (network, quota, auth, rate limit) to become an optional manual check in the summary, so that the round doesn't stall or spin up containers to force it.

Acceptance:
- Given a check that calls an outside tool, When it fails for an environment reason (not the code), Then implement retries at most once, builds no new setup (containers, sandboxes) to force it, and marks the criterion `not verified: <reason>`.
- Given such a criterion, When implement ends, Then its report has a "Manual check (optional)" list with the exact steps to try it by hand.
- Given a failure caused by the code, When the check fails, Then implement fixes it as today (no fallback).

Technical notes:
- Where: `skills/implement/SKILL.md` (steps 2, 3 and the end report), and the integration test guide `skills/eng-implement/reference/test-levels/integration.md`.
- Related: TICKET009 (1b8985a), TICKET010 (73005fb).

## Comments

### 2026-12-15 claude
Landed on main in the squash commit "skills: outside-tool failures go manual".
