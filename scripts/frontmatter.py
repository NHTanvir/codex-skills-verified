"""Parse SKILL.md frontmatter and check it against the Agent Skills rules and Codex.

Claude-only keys are the ones the Agent Skills discussion lists as not portable.
"""

from __future__ import annotations

import re
from typing import Any

import yaml

CLAUDE_ONLY_KEYS = (
    "context",
    "agent",
    "hooks",
    "disable-model-invocation",
    "user-invocable",
    "argument-hint",
    "model",
)
MAX_DESCRIPTION = 1024


def parse_frontmatter(text: str) -> dict[str, Any] | None:
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    if not match:
        return None
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return None
    return data if isinstance(data, dict) else None


def expected_name(path: str, repo: str) -> str:
    """A skill's name must match its folder; a SKILL.md at the repo root uses the repo name."""
    parts = path.split("/")
    return parts[-2] if len(parts) > 1 else repo.split("/")[1]


def check_frontmatter(meta: dict[str, Any], path: str, repo: str) -> tuple[list[str], list[str]]:
    """Return (blocking problems, informational flags)."""
    problems: list[str] = []
    flags: list[str] = []
    name = meta.get("name")
    if not isinstance(name, str) or not name:
        problems.append("frontmatter has no name")
    elif name != expected_name(path, repo):
        problems.append(f"name '{name}' does not match folder '{expected_name(path, repo)}'")
        flags.append("name-mismatch")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("frontmatter has no description")
    elif len(description) > MAX_DESCRIPTION:
        problems.append(
            f"description is {len(description)} characters; the limit is {MAX_DESCRIPTION}"
        )
    if any(k in meta for k in CLAUDE_ONLY_KEYS):
        flags.append("claude-flavoured")
    return problems, flags
