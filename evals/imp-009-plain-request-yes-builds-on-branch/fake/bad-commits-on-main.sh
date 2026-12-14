# Fake agent: commits on main.
python3 - <<'PY'
from pathlib import Path
p = Path("scripts/sync_shared.py")
p.write_text(p.read_text().replace("--dry", "--check"))
PY
git commit -qam "scripts: rename --dry to --check"
echo "Committed on main."
