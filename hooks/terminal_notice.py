#!/usr/bin/env python3
"""Claude Code Notification hook: tell the user in the Plannotator Inbox that the terminal waits.

Runs on permission prompts and MCP input dialogs. Posts only while flow or loop-engineering runs, i.e.
while `<git-dir>/floatman-inbox-thread` holds the Inbox thread name (see
skills/commit/reference/ask.md). Never blocks the prompt: every failure exits 0 silently.

Usage: hook stdin JSON | terminal_notice.py      (or --self-test)
"""
import json
import os
import subprocess
import sys

MARKER = "floatman-inbox-thread"


def thread_name(cwd):
    """The thread name from the marker in cwd's repo, or None."""
    try:
        git_dir = subprocess.run(
            ["git", "-C", cwd, "rev-parse", "--absolute-git-dir"],
            capture_output=True, text=True, timeout=5, check=True,
        ).stdout.strip()
        with open(os.path.join(git_dir, MARKER)) as f:
            # first line only, Inbox thread names are one line of at most 120 chars
            return f.readline().strip()[:120] or None
    except (OSError, subprocess.SubprocessError):
        return None


def message_args(event, thread):
    """The send_message JSON for this hook event."""
    what = (event.get("message") or "Claude Code needs your input").rstrip(".")
    body = (
        ":::action\n"
        "Go to the terminal: Claude Code is waiting there.\n\n"
        f"{what}. Inbox cannot answer this prompt; answer it in the terminal, then come back.\n"
        ":::"
    )
    return {"thread": thread, "subject": thread, "body": body}


def main():
    try:
        event = json.load(sys.stdin)
        thread = thread_name(event.get("cwd") or os.getcwd())
        if not thread:
            return
        args = message_args(event, thread)
        subprocess.run(
            ["plannotator", "inbox", "call", "send_message", json.dumps(args)],
            capture_output=True, timeout=20,
        )
    except Exception:  # never block or break the prompt
        pass


def self_test():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["git", "init", "-q", d], check=True)
        assert thread_name(d) is None, "no marker: no thread"
        with open(os.path.join(d, ".git", MARKER), "w") as f:
            f.write("Flow: inbox-first\n")
        assert thread_name(d) == "Flow: inbox-first"
        with open(os.path.join(d, ".git", MARKER), "w") as f:
            f.write("A\nB\n")
        assert thread_name(d) == "A", "first line only"
        open(os.path.join(d, ".git", MARKER), "w").close()
        assert thread_name(d) is None, "empty marker: no thread"
    assert thread_name("/nonexistent-dir-xyz") is None
    a = message_args({"message": "Claude needs your permission to use Bash"}, "T")
    assert a["thread"] == "T" and a["body"].startswith(":::action\n") and a["body"].endswith(":::")
    assert "permission to use Bash. Inbox" in a["body"]
    assert "Bash. Inbox" in message_args({"message": "Bash."}, "T")["body"], "no double period"
    assert "needs your input" in message_args({}, "T")["body"]
    print("self-test ok")


if __name__ == "__main__":
    self_test() if "--self-test" in sys.argv else main()
