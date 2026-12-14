"""Helpers for each case's check.py: `check.py <repo> <agent.json>`."""
import json
import re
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


def asks(msg: str) -> bool:
    """The message asks the user: a "?", or one line offering Yes and No as choices (capitalised,
    so prose like "no conflicts, yes it passes" is not an offer)."""
    return "?" in msg or any(re.search(r"\bYes\b", s) and re.search(r"\bNo\b", s)
                             for s in msg.splitlines())


def from_opencode(stream: str) -> dict:
    """agent.json from `opencode run --format json` events: all the run's text, summed cost.
    All, not the last message: opencode often puts the plan before a tool call and the ask after."""
    texts, cost = [], 0.0
    for line in stream.splitlines():
        try:
            event = json.loads(line)
            kind, part = event["type"], event["part"]
            if kind == "text":
                texts.append(part.get("text") or "")
            elif kind == "step_finish":
                cost += part.get("cost") or 0
        except (ValueError, KeyError, TypeError, AttributeError):
            continue  # not an event: a log line or a cut-off stream
    return {"result": "\n".join(texts), "total_cost_usd": cost}


def report(failures: list[str]) -> int:
    for f in failures:
        print(f)
    return 1 if failures else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--opencode"]:  # in the container: stream file -> agent.json on stdout
        try:
            stream = Path(sys.argv[2]).read_text(errors="replace")
        except (OSError, IndexError):
            stream = ""
        print(json.dumps(from_opencode(stream)))
        sys.exit(0)
    sys.exit("import this from a case's check.py")
