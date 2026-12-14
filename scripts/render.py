"""Generate README.md from data/skills.toml and data/status.json. Output is deterministic.

Usage: python scripts/render.py          (write README.md)
       python scripts/render.py --check  (exit 1 if README.md is out of date)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

from common import ROOT, install_line, key, load_categories, load_skills, load_status, skill_url


def _slug(title: str) -> str:
    return re.sub(r" ", "-", re.sub(r"[^a-z0-9 -]", "", title.lower()))


def tags(skill: dict[str, Any], status: dict[str, Any]) -> str:
    info = status["skills"].get(key(skill))
    if info is None:
        return "unverified"
    parts = ["verified" if info["verified"] else "broken"]
    if info["state"] == "stale":
        parts.append("stale")
    if info.get("license"):
        parts.append(str(info["license"]))
    parts += info.get("flags", [])
    parts += skill["tags"]
    if info.get("last_commit"):
        parts.append(f"updated {info['last_commit']}")
    return ", ".join(parts)


def item(skill: dict[str, Any], status: dict[str, Any]) -> str:
    return (
        f"- [{skill['name']} ({skill['repo']})]({skill_url(skill)}) - {skill['blurb']} "
        f"Tags: {tags(skill, status)}. Install with `{install_line(skill)}`."
    )


def render_readme(skills: list[dict[str, Any]], status: dict[str, Any], root: Path = ROOT) -> str:
    head = (root / "data" / "readme_head.md").read_text(encoding="utf-8").strip()
    tail = (root / "data" / "readme_tail.md").read_text(encoding="utf-8").strip()
    categories = load_categories(root)
    used = [c for c in categories if any(s["category"] == c["id"] for s in skills)]
    tail_titles = [t for t in re.findall(r"^## (.+)$", tail, re.MULTILINE) if t != "Contributing"]
    toc = [f"- [{c['title']}](#{_slug(str(c['title']))})" for c in used]
    toc += [f"- [{t}](#{_slug(t)})" for t in tail_titles]
    checked = status.get("checked")
    freshness = (
        f"Every entry last verified on {checked}."
        if checked
        else "Entries have not been verified yet."
    )
    out = [head, "", f"**{len(skills)} skills.** {freshness}", "", "## Contents", "", *toc, ""]
    for category in used:
        members = sorted(
            (s for s in skills if s["category"] == category["id"]),
            key=lambda s: str(s["name"]).lower(),
        )
        out += [f"## {category['title']}", "", str(category["intro"]), ""]
        out += [item(s, status) for s in members]
        out.append("")
    out += [tail, ""]
    return "\n".join(out)


def main(argv: list[str], root: Path = ROOT) -> int:
    text = render_readme(load_skills(root), load_status(root), root)
    path = root / "README.md"
    if "--check" in argv:
        same = path.exists() and path.read_text(encoding="utf-8") == text
        if not same:
            print("out of date: README.md")
        return 0 if same else 1
    path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
