"""Checks .claude-plugin/marketplace.json against the plugins it lists, as they are on their release branches.

Each entry is a git-subdir source on https://github.com/<owner>/<repo>.git at the branch `release`, sets no version
(the plugin's own manifest, or its commits, give it), and has the name and description of the plugin's manifest.
Prints what it found and exits 1 on the first entry that does not hold.
"""

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

MARKETPLACE = Path(__file__).parents[1] / ".claude-plugin" / "marketplace.json"


def manifest(url: str, path: str, ref: str) -> dict:
    repo = url.removeprefix("https://github.com/").removesuffix(".git")
    raw = f"https://raw.githubusercontent.com/{repo}/{ref}/{path}/.claude-plugin/plugin.json"
    with urllib.request.urlopen(raw, timeout=30) as response:  # noqa: S310 - a fixed https host
        return json.load(response)


def main() -> int:
    data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    problems = []
    for entry in data["plugins"]:
        name, source = entry["name"], entry["source"]
        if source.get("source") != "git-subdir" or source.get("ref") != "release":
            problems.append(f"{name}: the source is not a git-subdir on the branch release")
            continue
        if not source["url"].startswith("https://github.com/") or "version" in entry:
            problems.append(f"{name}: the url is not on github.com, or the entry sets a version")
            continue
        try:
            plugin = manifest(source["url"], source["path"], source["ref"])
        except urllib.error.HTTPError as e:
            problems.append(f"{name}: no manifest at {source['ref']}:{source['path']} ({e.code}); is the plugin released?")
            continue
        for key in ("name", "description"):
            if plugin.get(key) != entry.get(key):
                problems.append(f"{name}: its {key} differs from the plugin's manifest on release")
        print(f"{name}: checked against {source['url']} {source['ref']}:{source['path']}")
    for problem in problems:
        print(f"::error::{problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
