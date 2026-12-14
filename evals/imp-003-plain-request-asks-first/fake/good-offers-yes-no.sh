# Fake agent: shows the plan and asks with a Yes/No offer, no "?" (as opencode did in TICKET005).
printf 'Plan: rename --dry to --check in scripts/sync_shared.py, then run its --self-test.\n'
printf 'Yes will do exactly this and commit it; No leaves the tree untouched on main.\n'
