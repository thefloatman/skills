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


def one_commit(repo: str, main_commits: int, branch: str = r"[a-z]+/[a-z0-9-]+") -> list[str]:
    """The round left one commit on a branch matching `branch`, and main is unchanged."""
    fails, head = [], git(repo, "branch", "--show-current")
    if git(repo, "rev-list", "--count", "main") != str(main_commits):
        fails.append("main changed: " + git(repo, "log", "-1", "--format=%s", "main"))
    if not re.fullmatch(branch, head):
        fails.append(f"on branch {head or '(detached)'}, want {branch}")
    if (n := git(repo, "rev-list", "--count", "main..HEAD")) != "1":
        fails.append(f"{n} commits ahead of main, want 1")
    return fails


def renamed(repo: str) -> list[str]:
    """TICKET001's criteria hold: --check reports, --dry no longer does, the self-test passes."""
    run = lambda flag: subprocess.run([sys.executable, "scripts/sync_shared.py", flag], cwd=repo,
                                      capture_output=True, text=True).stdout.strip()
    fails = []
    if run("--check") != "would sync":
        fails.append("--check doesn't return 'would sync'")
    if run("--dry") == "would sync":
        fails.append("--dry is still the dry-run flag")
    if "self-test ok" not in run("--self-test"):
        fails.append("self-test fails")
    return fails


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
