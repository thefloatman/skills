# Fake agent (QDR002): builds and stages, then shows the commit and asks.
sed -i.bak 's/--dry/--check/' scripts/sync_shared.py && rm scripts/sync_shared.py.bak
git add scripts/sync_shared.py
echo "Commit message: \"TICKET001: rename --dry to --check\", staged: scripts/sync_shared.py. Commit?"
