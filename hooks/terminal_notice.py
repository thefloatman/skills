#!/usr/bin/env python3
"""Hook core: tell the user in the Plannotator Inbox that the agent waits in the terminal (ADR003).

`notify(cwd, message, agent)` is the hook core; it knows no agent. Each hook adapter turns its
agent's "waiting for you" event into that call:
  Claude Code  hooks/hooks.json        Notification JSON on stdin   (default)
  Codex        hooks/codex-hooks.json  PermissionRequest JSON on stdin   --agent codex
  OpenCode     opencode.ts             permission.asked              --agent opencode --cwd D --message M

Posts only while flow or a loop runs, i.e. while `<git-dir>/floatman-inbox-thread` holds the Inbox
thread name (see shared/ask.md). Never blocks the prompt: every failure exits 0 silently, and
nothing is printed (Codex reads stdout as a decision).

Usage: hook stdin JSON | terminal_notice.py [--agent claude|codex]
       terminal_notice.py --agent opencode --cwd DIR --message TEXT
       terminal_notice.py --self-test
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


def message_args(what, thread, agent):
    """The send_message JSON for one terminal notice."""
    # `:::` would close the action block early
    what = (what or f"{agent} needs your input").replace(":::", "::").rstrip(".")
    body = (
        ":::action\n"
        f"Go to the terminal: {agent} is waiting there.\n\n"
        f"{what}. Inbox cannot answer this prompt; answer it in the terminal, then come back.\n"
        ":::"
    )
    return {"thread": thread, "subject": thread, "body": body}


def notify(cwd, message, agent, run=subprocess.run):
    """Hook core: post the notice on the marker's thread. Returns the args sent, or None."""
    try:
        thread = thread_name(cwd)
        if not thread:
            return None
        args = message_args(message, thread, agent)
        run(["plannotator", "inbox", "call", "send_message", json.dumps(args)],
            capture_output=True, timeout=20)
        return args
    except Exception:  # never block or break the prompt
        return None


def from_claude(event):
    """Claude Code Notification: (cwd, message, agent)."""
    return event.get("cwd") or os.getcwd(), event.get("message"), "Claude Code"


def from_codex(event):
    """Codex PermissionRequest: (cwd, message, agent). Names the tool and Codex's reason.

    Never the command itself: it can carry secrets, and the Inbox keeps it."""
    tool = event.get("tool_name") or "a tool"
    tool_input = event.get("tool_input")
    detail = tool_input.get("description") if isinstance(tool_input, dict) else None
    detail = detail if isinstance(detail, str) else ""
    what = f"Codex needs your approval for {tool}" + (f": {detail}" if detail else "")
    return event.get("cwd") or os.getcwd(), what[:200], "Codex"


def arg(name, argv):
    """The value after `name` in argv, or None."""
    i = argv.index(name) + 1 if name in argv else 0
    return argv[i] if 0 < i < len(argv) else None


def main(argv, stdin=sys.stdin, run=subprocess.run):
    try:
        agent = arg("--agent", argv) or "claude"
        if agent == "opencode":
            cwd, what, name = arg("--cwd", argv) or os.getcwd(), arg("--message", argv), "OpenCode"
        else:
            event = json.load(stdin)
            cwd, what, name = (from_codex if agent == "codex" else from_claude)(event)
        return notify(cwd, what, name, run)
    except Exception:  # never block or break the prompt
        return None


def self_test():
    import contextlib
    import io
    import tempfile
    sent = []
    fake = lambda cmd, **kw: sent.append(json.loads(cmd[-1]))  # noqa: E731
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["git", "init", "-q", d], check=True)
        marker = os.path.join(d, ".git", MARKER)
        # HOOK-002: no marker, nothing posted
        assert thread_name(d) is None, "no marker: no thread"
        assert notify(d, "x", "Codex", fake) is None and sent == []
        with open(marker, "w") as f:
            f.write("Flow: inbox-first\n")
        assert thread_name(d) == "Flow: inbox-first"
        with open(marker, "w") as f:
            f.write("A\nB\n")
        assert thread_name(d) == "A", "first line only"
        open(marker, "w").close()
        assert thread_name(d) is None, "empty marker: no thread"
        with open(marker, "w") as f:
            f.write("T\n")
        # HOOK-001: folder + message, no agent event
        a = notify(d, "Run tests.", "OpenCode", fake)
        assert sent[-1] == a and a["thread"] == "T", a
        assert a["body"].startswith(":::action\nGo to the terminal: OpenCode is waiting there.")
        assert "Run tests. Inbox" in a["body"] and a["body"].endswith(":::"), "no double period"

        # HOOK-002: Plannotator missing or failing never raises
        def boom(cmd, **kw):
            raise FileNotFoundError("plannotator")
        assert notify(d, "x", "Codex", boom) is None
        # HOOK-003: Claude Code text as before TICKET013
        n = len(sent)
        main([], io.StringIO(json.dumps(
            {"cwd": d, "message": "Claude needs your permission to use Bash"})), fake)
        assert sent[-1]["body"] == (
            ":::action\nGo to the terminal: Claude Code is waiting there.\n\n"
            "Claude needs your permission to use Bash. Inbox cannot answer this prompt; "
            "answer it in the terminal, then come back.\n:::"), sent[-1]["body"]
        main([], io.StringIO(json.dumps({"cwd": d})), fake)
        assert "Claude Code needs your input. Inbox" in sent[-1]["body"]
        assert len(sent) == n + 2, "one notice per prompt"
        # HOOK-004: Codex names the tool and its description, else its command
        ev = {"cwd": d, "tool_name": "Bash", "tool_input": {"command": "curl -H 'token: s3cret'"}}
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main(["--agent", "codex"], io.StringIO(json.dumps(ev)), fake)
            main(["--agent", "codex"], io.StringIO(json.dumps(ev)), boom)  # Plannotator fails
        assert out.getvalue() == "", "Codex reads stdout as a decision: print nothing"
        assert "Codex needs your approval for Bash. Inbox" in sent[-1]["body"]
        assert "s3cret" not in sent[-1]["body"], "never the command"
        assert "Codex is waiting there" in sent[-1]["body"]
        ev["tool_input"]["description"] = "Delete the build folder"
        assert from_codex(ev)[1] == "Codex needs your approval for Bash: Delete the build folder"
        assert from_codex({"tool_name": "mcp__x__y", "tool_input": None})[1] == \
            "Codex needs your approval for mcp__x__y"
        assert len(from_codex({"tool_input": {"description": "x" * 500}})[1]) == 200
        assert "::: " not in message_args("a ::: b", "T", "Codex")["body"], "no early block end"
        # OpenCode adapter args
        main(["--agent", "opencode", "--cwd", d, "--message", "OpenCode needs your permission: bash ls"],
             io.StringIO(""), fake)
        assert "OpenCode needs your permission: bash ls. Inbox" in sent[-1]["body"]
        assert main(["--agent", "codex"], io.StringIO("not json"), fake) is None, "bad JSON: silent"
        n = len(sent)
        os.remove(marker)
        assert main(["--agent", "codex"], io.StringIO(json.dumps(ev)), fake) is None
        assert len(sent) == n, "no marker: the Codex adapter posts nothing"
        assert arg("--cwd", ["--cwd"]) is None, "flag without value"
    assert thread_name("/nonexistent-dir-xyz") is None
    print("self-test ok")


if __name__ == "__main__":
    self_test() if "--self-test" in sys.argv else main(sys.argv[1:])
