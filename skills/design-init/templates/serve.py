"""Serve design/ on 127.0.0.1 with a live /manifest.json of components, UI kits and mockups.

Usage: python3 design/serve.py [--port 8000] [--open] [--check]
"""

import argparse
import functools
import json
import re
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List

HERE = Path(__file__).parent
CARD = re.compile(r"<!--\s*@dsCard(.*?)-->")
ATTR = re.compile(r'(\w+)=(?:"([^"]*)"|(\S+))')
TITLE = re.compile(r"<title>(.*?)</title>", re.S)


def _card(page: Path) -> Dict[str, str]:
    """Attributes of the page's `<!-- @dsCard ... -->` line, if any (first 5 lines)."""
    head = "\n".join(page.read_text(encoding="utf-8").splitlines()[:5])
    m = CARD.search(head)
    return {k: v or bare for k, v, bare in ATTR.findall(m.group(1))} if m else {}


def _title(page: Path) -> str:
    m = TITLE.search(page.read_text(encoding="utf-8"))
    return m.group(1).strip() if m else page.parent.name


def manifest(root: Path = HERE) -> Dict[str, List[Dict[str, Any]]]:
    components = []
    for page in sorted(root.glob("components/*/preview.html")):
        card = _card(page)
        components.append(
            {
                "name": page.parent.name,
                "group": card.get("group", ""),
                "height": int(card.get("height", 240)),
                "subtitle": card.get("subtitle", ""),
                "path": page.relative_to(root).as_posix(),
            }
        )
    # Cover first, then by group and name
    components.sort(key=lambda c: (c["name"] != "Cover", c["group"], c["name"]))

    ui_kits = [
        {
            "name": _card(page).get("name", page.parent.name),
            "subtitle": _card(page).get("subtitle", ""),
            "path": page.parent.relative_to(root).as_posix() + "/",
        }
        for page in sorted(root.glob("ui_kits/*/index.html"))
    ]

    mockups = []
    for folder in root.glob("mockups/*/"):
        if not folder.is_dir():
            continue
        pages = sorted(p.name for p in folder.glob("*.html"))
        index = folder / "index.html"
        mockups.append(
            {
                "id": folder.name.split("-", 1)[0],
                "title": _title(index) if index.exists() else folder.name,
                "path": folder.relative_to(root).as_posix() + "/",
                "pages": [p for p in pages if p != "index.html"],
                "modified": max((p.stat().st_mtime for p in folder.iterdir()), default=0),
            }
        )
    mockups.sort(key=lambda m: m["modified"], reverse=True)
    return {"components": components, "uiKits": ui_kits, "mockups": mockups}


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802 (stdlib name)
        if self.path.split("?", 1)[0] != "/manifest.json":
            return super().do_GET()
        body = json.dumps(manifest()).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def check() -> None:
    data = manifest()
    for kind, items in data.items():
        for item in items:
            assert (HERE / item["path"]).exists(), f"{kind}: missing {item['path']}"
            for page in item.get("pages", []):
                assert (HERE / item["path"] / page).exists(), f"{kind}: missing {page}"
        print(f"{kind}: {len(items)}")
    print("ok")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--open", action="store_true", help="open the browser")
    parser.add_argument("--check", action="store_true", help="validate the manifest and exit")
    args = parser.parse_args()
    if args.check:
        return check()
    handler = functools.partial(Handler, directory=str(HERE))
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"Serving {HERE} at {url}")
    if args.open:
        webbrowser.open(url)
    server.serve_forever()


if __name__ == "__main__":
    main()
