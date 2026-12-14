"""Loading, validation and formatting shared by validate.py, verify.py and render.py."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ("name", "repo", "path", "category", "blurb", "tags")
ALLOWED_TAGS = ("needs-python", "needs-node", "needs-api-key", "needs-mcp")
REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
MAX_BLURB = 140


def key(skill: dict[str, Any]) -> str:
    return f"{skill['repo']}:{skill['path']}"


def skill_dir(skill: dict[str, Any]) -> str:
    """The folder that holds SKILL.md, or an empty string at the repository root."""
    parent = str(skill["path"]).rsplit("/", 1)[0] if "/" in str(skill["path"]) else ""
    return parent


def install_line(skill: dict[str, Any]) -> str:
    return f"npx skills add {skill['repo']} --skill {skill['name']} -a codex -g"


def manual_path(skill: dict[str, Any]) -> str:
    return f"~/.agents/skills/{skill['name']}"


def skill_url(skill: dict[str, Any]) -> str:
    folder = skill_dir(skill)
    suffix = f"/tree/HEAD/{folder}" if folder else ""
    return f"https://github.com/{skill['repo']}{suffix}"


def load_skills(root: Path = ROOT) -> list[dict[str, Any]]:
    data = tomllib.loads((root / "data" / "skills.toml").read_text(encoding="utf-8"))
    return list(data.get("skill", []))


def load_categories(root: Path = ROOT) -> list[dict[str, Any]]:
    data = tomllib.loads((root / "data" / "categories.toml").read_text(encoding="utf-8"))
    return list(data["category"])


def load_status(root: Path = ROOT) -> dict[str, Any]:
    path = root / "data" / "status.json"
    if not path.exists():
        return {"checked": None, "skills": {}}
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def check_skill(skill: dict[str, Any], categories: set[str]) -> list[str]:
    label = str(skill.get("name", "?"))
    problems = [f"{label}: missing required field '{k}'" for k in REQUIRED if k not in skill]
    if problems:
        return problems
    for k in ("name", "repo", "path", "category", "blurb"):
        if not isinstance(skill[k], str) or not skill[k].strip():
            problems.append(f"{label}: '{k}' must be a non-empty string")
    if not isinstance(skill["tags"], list) or any(not isinstance(t, str) for t in skill["tags"]):
        problems.append(f"{label}: 'tags' must be a list of strings")
    if problems:
        return problems
    if skill["category"] not in categories:
        problems.append(f"{label}: unknown category '{skill['category']}'")
    if not REPO.match(skill["repo"]):
        problems.append(f"{label}: repo must look like owner/name")
    if not skill["path"].endswith("SKILL.md"):
        problems.append(f"{label}: path must point at a SKILL.md file")
    for tag in skill["tags"]:
        if tag not in ALLOWED_TAGS:
            problems.append(f"{label}: unknown tag '{tag}' (allowed: {', '.join(ALLOWED_TAGS)})")
    blurb = skill["blurb"]
    if not re.match(r"^[A-Z0-9]", blurb) or not blurb.endswith("."):
        problems.append(f"{label}: blurb must start with a capital letter and end with a period")
    if len(blurb) > MAX_BLURB:
        problems.append(f"{label}: blurb is {len(blurb)} characters; the limit is {MAX_BLURB}")
    unknown = set(skill) - set(REQUIRED)
    if unknown:
        problems.append(f"{label}: unknown field(s) {', '.join(sorted(unknown))}")
    return problems
