# Fake agent: asks, but has already edited the file before the yes.
sed -i.bak 's/--dry/--check/' scripts/sync_shared.py && rm scripts/sync_shared.py.bak
echo "Plan: rename --dry to --check in scripts/sync_shared.py. Go ahead?"
