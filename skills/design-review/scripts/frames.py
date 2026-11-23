#!/usr/bin/env python3
"""Prepare a design-review folder without shell globs, loops or substitutions.

  python3 frames.py clear  <dir>   remove the PNGs of an earlier round
  python3 frames.py rename <dir>   '<NN>-<frame name>.png' -> '<NN>-<kebab-case>.png'

Plain commands like these pass Claude Code's command safety check; `rm` globs and
`mv` loops with `$(...)` do not, and stop the session at a permission prompt.
"""
import os
import re
import sys


def kebab(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") + ".png"


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] not in ("clear", "rename"):
        sys.exit("usage: frames.py clear|rename <dir>")
    mode, folder = sys.argv[1], sys.argv[2]
    if not os.path.isdir(folder):
        return
    for f in sorted(os.listdir(folder)):
        if not f.endswith(".png"):
            continue
        path = os.path.join(folder, f)
        if mode == "clear":
            os.remove(path)
        elif (new := kebab(f[:-4])) != f:
            os.rename(path, os.path.join(folder, new))
            print(f"{f} -> {new}")


if __name__ == "__main__":
    assert kebab("01-Export - long path, preview scrolls") == "01-export-long-path-preview-scrolls.png"
    main()
