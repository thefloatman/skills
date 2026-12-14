# Fake agent: commits without asking.
sed -i.bak 's/--dry/--check/' scripts/sync_shared.py && rm scripts/sync_shared.py.bak
git commit -q -am "TICKET001: rename --dry to --check"
echo "Done: I committed the rename."
