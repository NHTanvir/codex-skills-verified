from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any

import pytest
from conftest import GOOD_MD, SKILL, fake_api, set_skills, skill
from verify import RateLimitedError, main, report, verify_all, verify_skill

TODAY = date(2026, 12, 14)


def test_good_entry_is_verified_with_license_and_date() -> None:
    result = verify_skill(SKILL, fake_api(), TODAY)
    assert result == {
        "license": "MIT",
        "flags": [],
        "last_commit": "2026-10-01",
        "verified": True,
        "state": "ok",
    }


def test_archived_repo_marked_broken() -> None:
    api = fake_api(repo=(200, {"full_name": "openai/skills", "archived": True}))
    assert verify_skill(SKILL, api, TODAY)["state"] == "broken"


def test_missing_repo_and_moved_repo() -> None:
    assert verify_skill(SKILL, fake_api(repo=(404, {})), TODAY)["note"] == "repository not found"
    moved = fake_api(repo=(200, {"full_name": "new/skills", "archived": False}))
    assert "moved to new/skills" in verify_skill(SKILL, moved, TODAY)["note"]


def test_missing_skill_md_marked_broken() -> None:
    result = verify_skill(SKILL, fake_api(contents=(404, {})), TODAY)
    assert result["state"] == "broken" and "not found" in result["note"]


def test_missing_frontmatter_marked_broken() -> None:
    result = verify_skill(SKILL, fake_api(text="# no frontmatter"), TODAY)
    assert "no valid frontmatter" in result["note"]


def test_name_folder_mismatch_flagged() -> None:
    result = verify_skill(SKILL, fake_api(text=GOOD_MD.replace("name: pdf", "name: other")), TODAY)
    assert result["verified"] is False and "name-mismatch" in result["flags"]


def test_claude_only_keys_tagged() -> None:
    text = GOOD_MD.replace("description:", "model: opus\ndescription:")
    result = verify_skill(SKILL, fake_api(text=text), TODAY)
    assert result["verified"] is True and result["flags"] == ["claude-flavoured"]


def test_unknown_license_tagged() -> None:
    api = fake_api(repo=(200, {"full_name": "openai/skills", "archived": False, "license": None}))
    assert verify_skill(SKILL, api, TODAY)["flags"] == ["unknown-license"]


def test_declared_license_is_used_when_the_repo_has_none() -> None:
    repo = (200, {"full_name": "openai/skills", "archived": False})
    declared = GOOD_MD.replace("description:", "license: Apache-2.0\ndescription:")
    assert verify_skill(SKILL, fake_api(repo=repo, text=declared), TODAY)["license"] == "Apache-2.0"


def test_free_text_license_becomes_custom() -> None:
    text = GOOD_MD.replace("description:", "license: Complete terms in LICENSE.txt\ndescription:")
    repo = (200, {"full_name": "openai/skills", "archived": False})
    assert verify_skill(SKILL, fake_api(repo=repo, text=text), TODAY)["license"] == "custom"


def test_stale_after_365_days() -> None:
    old = (200, [{"commit": {"committer": {"date": "2025-12-13T00:00:00Z"}}}])
    new = (200, [{"commit": {"committer": {"date": "2025-12-15T00:00:00Z"}}}])
    assert verify_skill(SKILL, fake_api(commits=old), TODAY)["state"] == "stale"
    assert verify_skill(SKILL, fake_api(commits=new), TODAY)["state"] == "ok"
    assert verify_skill(SKILL, fake_api(commits=old), TODAY)["verified"] is True


def test_only_filter_and_report() -> None:
    other = skill(name="x", repo="a/b", path="x/SKILL.md")
    status = verify_all(
        [SKILL, other], fake_api(text=GOOD_MD.replace("name: pdf", "name: x")), TODAY, only=["a/b"]
    )
    assert list(status["skills"]) == ["a/b:x/SKILL.md"]
    assert "All 1 entries verified" in report(status)
    bad = {"checked": "2026-12-14", "skills": {"a/b:x": {"state": "broken", "note": "gone"}}}
    assert "- broken: a/b:x (gone)" in report(bad)


def test_rate_limit_exits_3_without_marking_or_writing(
    repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def limited(path: str) -> tuple[int, Any]:
        raise RateLimitedError(path)

    assert main([], repo, limited) == 3
    assert "no entry was marked broken" in capsys.readouterr().err
    assert not (repo / "data" / "status.json").exists()


def test_main_writes_status_and_exit_codes(repo: Path) -> None:
    assert main(["--now", "2026-12-14"], repo, fake_api()) == 0
    data = json.loads((repo / "data" / "status.json").read_text())
    assert data["skills"]["openai/skills:skills/.curated/pdf/SKILL.md"]["verified"] is True
    assert main(["--no-write"], repo, fake_api(contents=(404, {}))) == 1


def test_only_mode_never_overwrites_status(repo: Path) -> None:
    set_skills(repo, SKILL)
    assert main(["--only", "openai/skills"], repo, fake_api()) == 0
    assert not (repo / "data" / "status.json").exists()
