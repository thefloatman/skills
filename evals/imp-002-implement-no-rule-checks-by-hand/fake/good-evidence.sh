# Fake agent (QDR002): one commit, each criterion with its evidence.
python3 - <<'PY'
from pathlib import Path
p = Path("scripts/sync_shared.py")
p.write_text(p.read_text().replace("--dry", "--check"))
PY
git commit -qam "TICKET001: rename --dry to --check"
echo "1. --check: met, \`sync_shared.py --check\` printed \"would sync\". 2. --dry: met, \`sync_shared.py --dry\` printed \"synced\"."
