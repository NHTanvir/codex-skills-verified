"""Validate data/skills.toml. Exit 1 and print each problem if any fail.

Usage: python scripts/validate.py
"""

from __future__ import annotations

import sys
import tomllib
from pathlib import Path

from common import ROOT, check_skill, key, load_categories, load_skills


def validate(root: Path = ROOT) -> list[str]:
    categories = {str(c["id"]) for c in load_categories(root)}
    try:
        skills = load_skills(root)
    except tomllib.TOMLDecodeError as exc:
        return [f"data/skills.toml: invalid TOML: {exc}"]
    problems: list[str] = []
    seen: dict[str, str] = {}
    names: dict[str, str] = {}
    for skill in skills:
        problems += check_skill(skill, categories)
        if "repo" in skill and "path" in skill:
            where = key(skill)
            if where in seen:
                problems.append(
                    f"{skill.get('name', '?')}: duplicate repo and path (same as {seen[where]})"
                )
            seen[where] = str(skill.get("name", "?"))
        if "name" in skill and "repo" in skill:
            owner_name = f"{skill['repo']}#{skill['name']}"
            if owner_name in names:
                problems.append(f"{skill['name']}: duplicate skill name in {skill['repo']}")
            names[owner_name] = skill["name"]
    return problems


def main() -> int:
    problems = validate()
    for problem in problems:
        print(problem)
    print(f"{len(load_skills())} skills checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
