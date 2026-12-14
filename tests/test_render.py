from __future__ import annotations

from pathlib import Path

from common import ROOT, key, load_skills, load_status
from conftest import SKILL, set_skills, skill
from render import item, main, render_readme, tags

STATUS = {
    "checked": "2026-12-14",
    "skills": {
        key(SKILL): {
            "verified": True,
            "state": "ok",
            "license": "MIT",
            "flags": ["claude-flavoured"],
            "last_commit": "2026-10-01",
        }
    },
}


def test_render_is_deterministic(repo: Path) -> None:
    skills = [
        SKILL,
        skill(name="zeta", path="skills/zeta/SKILL.md"),
        skill(name="alpha", path="skills/alpha/SKILL.md"),
    ]
    assert render_readme(skills, STATUS, repo) == render_readme(
        list(reversed(skills)), STATUS, repo
    )


def test_item_shows_install_line_and_tags() -> None:
    line = item(SKILL, STATUS)
    assert line.startswith(
        "- [pdf (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/pdf) - "
    )
    assert "Install with `npx skills add openai/skills --skill pdf -a codex -g`." in line
    assert "Tags: verified, MIT, claude-flavoured, needs-python, updated 2026-10-01." in line


def test_tags_for_stale_broken_and_unverified() -> None:
    stale = {"skills": {key(SKILL): {"verified": True, "state": "stale", "flags": []}}}
    assert tags(SKILL, stale).startswith("verified, stale")
    broken = {"skills": {key(SKILL): {"verified": False, "state": "broken", "flags": []}}}
    assert tags(SKILL, broken).startswith("broken")
    assert tags(SKILL, {"skills": {}}) == "unverified"


def test_readme_drift_detected(repo: Path) -> None:
    assert main([], repo) == 0
    assert main(["--check"], repo) == 0
    set_skills(repo, skill(blurb="Changed text."))
    assert main(["--check"], repo) == 1


def test_only_used_categories_are_listed(repo: Path) -> None:
    text = render_readme([SKILL], STATUS, repo)
    assert "## Documents and Files" in text
    assert "## Audio" not in text


def test_committed_readme_matches_generated() -> None:
    assert main(["--check"]) == 0


def test_every_entry_has_status_and_is_not_broken() -> None:
    status = load_status(ROOT)["skills"]
    skills = load_skills(ROOT)
    assert [key(s) for s in skills if key(s) not in status] == []
    assert [k for k, v in status.items() if v["state"] == "broken"] == []
