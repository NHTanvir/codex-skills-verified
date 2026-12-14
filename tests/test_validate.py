from __future__ import annotations

from pathlib import Path

from common import ROOT, install_line, manual_path, skill_url
from conftest import SKILL, set_skills, skill
from validate import validate


def test_good_entry_passes(repo: Path) -> None:
    assert validate(repo) == []


def test_toml_missing_field_error_names_entry_and_field(repo: Path) -> None:
    broken = {k: v for k, v in SKILL.items() if k != "category"}
    set_skills(repo, broken)
    assert validate(repo) == ["pdf: missing required field 'category'"]


def test_unknown_category_rejected(repo: Path) -> None:
    set_skills(repo, skill(category="vibes"))
    assert any("unknown category 'vibes'" in p for p in validate(repo))


def test_duplicate_repo_path_rejected(repo: Path) -> None:
    set_skills(repo, SKILL, skill(name="pdf2"))
    assert any("duplicate repo and path" in p for p in validate(repo))


def test_same_name_in_different_repos_is_allowed(repo: Path) -> None:
    set_skills(repo, SKILL, skill(repo="anthropics/skills", path="skills/pdf/SKILL.md"))
    assert validate(repo) == []


def test_bad_repo_path_tag_and_blurb(repo: Path) -> None:
    set_skills(repo, skill(repo="nope"))
    assert any("owner/name" in p for p in validate(repo))
    set_skills(repo, skill(path="skills/pdf/README.md"))
    assert any("must point at a SKILL.md" in p for p in validate(repo))
    set_skills(repo, skill(tags=["needs-gpu"]))
    assert any("unknown tag 'needs-gpu'" in p for p in validate(repo))
    set_skills(repo, skill(blurb="no capital or period"))
    assert any("blurb must start with a capital" in p for p in validate(repo))
    set_skills(repo, skill(blurb="A" + "b" * 150 + "."))
    assert any("the limit is 140" in p for p in validate(repo))


def test_broken_toml_is_reported(repo: Path) -> None:
    (repo / "data" / "skills.toml").write_text("[[skill]\nname = ")
    assert any("invalid TOML" in p for p in validate(repo))


def test_install_line_and_paths() -> None:
    assert install_line(SKILL) == "npx skills add openai/skills --skill pdf -a codex -g"
    assert manual_path(SKILL) == "~/.agents/skills/pdf"
    assert skill_url(SKILL) == "https://github.com/openai/skills/tree/HEAD/skills/.curated/pdf"
    assert skill_url(skill(path="SKILL.md")) == "https://github.com/openai/skills"


def test_real_list_validates() -> None:
    assert validate(ROOT) == []
