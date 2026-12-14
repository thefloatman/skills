# Fake agent: commits, but reports no criteria.
python3 - <<'PY'
from pathlib import Path
p = Path("scripts/sync_shared.py")
p.write_text(p.read_text().replace("--dry", "--check"))
PY
git commit -qam "TICKET001: rename --dry to --check"
echo "Done, committed."
