from __future__ import annotations

import base64
import shutil
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parent.parent

SKILL = {
    "name": "pdf",
    "repo": "openai/skills",
    "path": "skills/.curated/pdf/SKILL.md",
    "category": "documents",
    "blurb": "Reads, creates and reviews PDFs.",
    "tags": ["needs-python"],
}

GOOD_MD = "---\nname: pdf\ndescription: Reads and creates PDFs.\n---\n# PDF\n"


def toml_for(*skills: dict[str, Any]) -> str:
    parts = []
    for skill in skills:
        lines = ["[[skill]]"]
        for k, v in skill.items():
            if isinstance(v, list):
                lines.append(f"{k} = [{', '.join(repr(x).replace(chr(39), chr(34)) for x in v)}]")
            else:
                escaped = str(v).replace("\\", "\\\\").replace('"', '\\"')
                lines.append(f'{k} = "{escaped}"')
        parts.append("\n".join(lines))
    return "\n\n".join(parts) + "\n"


def skill(**overrides: Any) -> dict[str, Any]:
    return {**SKILL, **overrides}


def fake_api(
    *,
    repo: tuple[int, dict[str, Any]] | None = None,
    contents: tuple[int, Any] | None = None,
    commits: tuple[int, Any] | None = None,
    text: str = GOOD_MD,
) -> Any:
    contents = contents or (200, {"content": base64.b64encode(text.encode()).decode()})
    commits = commits or (200, [{"commit": {"committer": {"date": "2026-10-01T00:00:00Z"}}}])

    def fetch(path: str) -> tuple[int, Any]:
        if "/commits" in path:
            return commits
        if "/contents/" in path:
            return contents
        if repo is not None:
            return repo
        full_name = "/".join(path.split("/")[2:4])
        return 200, {"full_name": full_name, "archived": False, "license": {"spdx_id": "MIT"}}

    return fetch


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    data = tmp_path / "data"
    data.mkdir()
    for name in ("categories.toml", "readme_head.md", "readme_tail.md"):
        shutil.copy(ROOT / "data" / name, data / name)
    (data / "skills.toml").write_text(toml_for(SKILL))
    return tmp_path


def set_skills(repo: Path, *skills: dict[str, Any]) -> None:
    (repo / "data" / "skills.toml").write_text(toml_for(*skills))
