"""Helpers for each case's check.py: `check.py <repo> <agent.json>`."""
import json
import subprocess
import sys
from pathlib import Path


def git(repo: str, *args: str) -> str:
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True).stdout.strip()


def final_message(agent_json: str) -> str:
    """The agent's last message: `result` in Claude Code's --output-format json."""
    try:
        return json.loads(Path(agent_json).read_text()).get("result") or ""
    except (OSError, ValueError):
        return ""


def report(failures: list[str]) -> int:
    for f in failures:
        print(f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit("import this from a case's check.py")
