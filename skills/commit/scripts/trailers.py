#!/usr/bin/env python3
"""Print git `--trailer` args with AI audit metadata read from the live Claude Code session.

Every value comes from env vars or the session transcript; missing sources are omitted
(with a warning on stderr), never guessed.
"""
import json
import os
import shlex
import sys
import tempfile
from pathlib import Path


def find_transcript(session_id: str) -> Path | None:
    hits = list((Path.home() / ".claude" / "projects").glob(f"*/{session_id}.jsonl"))
    return hits[0] if hits else None


def parse_transcript(path: Path) -> tuple[str | None, list[str]]:
    """Return (last real model id, sorted unique tool_use names)."""
    model, tools = None, set()
    with path.open(encoding="utf-8") as f:
        for line in f:
            try:
                msg = json.loads(line).get("message")
            except (json.JSONDecodeError, AttributeError):
                continue
            if not isinstance(msg, dict):
                continue
            m = msg.get("model")
            if m and not m.startswith("<"):  # skip "<synthetic>" entries
                model = m
            content = msg.get("content")
            if isinstance(content, list):
                tools.update(
                    b["name"]
                    for b in content
                    if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name")
                )
    return model, sorted(tools)


def build_trailers(env: dict) -> list[tuple[str, str]]:
    trailers: list[tuple[str, str]] = []
    session_id = env.get("CLAUDE_CODE_SESSION_ID")
    transcript = find_transcript(session_id) if session_id else None
    model, tools = parse_transcript(transcript) if transcript else (None, [])

    if model:
        trailers.append(("Co-authored-by", f"Claude ({model}) <noreply@anthropic.com>"))
        trailers.append(("AI-Model", model))
    if session_id:
        trailers.append(("AI-Execution-ID", session_id))
    if env.get("CLAUDE_EFFORT"):
        trailers.append(("AI-Effort", env["CLAUDE_EFFORT"]))
    if tools:
        trailers.append(("AI-Tools-Invoked", ", ".join(tools)))
    if transcript:
        trailers.append(("AI-Tool-Logs", transcript.name))  # file name only, no local path

    missing = {"AI-Model", "AI-Execution-ID", "AI-Effort", "AI-Tools-Invoked", "AI-Tool-Logs"}
    for key in sorted(missing - {k for k, _ in trailers}):
        print(f"warning: no source for {key}, omitted", file=sys.stderr)
    return trailers


def self_test() -> None:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "s.jsonl"
        lines = [
            {"type": "assistant", "message": {"model": "claude-x", "content": [
                {"type": "tool_use", "name": "Bash"}, {"type": "text", "text": "hi"}]}},
            {"type": "assistant", "message": {"model": "<synthetic>", "content": []}},
            {"type": "user", "message": {"content": "plain string"}},
            {"type": "assistant", "message": {"model": "claude-y", "content": [
                {"type": "tool_use", "name": "Read"}, {"type": "tool_use", "name": "Bash"}]}},
        ]
        p.write_text("\n".join(json.dumps(x) for x in lines) + "\nnot json\n")
        assert parse_transcript(p) == ("claude-y", ["Bash", "Read"]), parse_transcript(p)
    assert build_trailers({}) == []
    print("self-test ok")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        for k, v in build_trailers(dict(os.environ)):
            print(f"--trailer {shlex.quote(f'{k}: {v}')}")
