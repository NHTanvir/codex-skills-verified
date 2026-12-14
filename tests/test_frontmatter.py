from __future__ import annotations

from frontmatter import check_frontmatter, expected_name, parse_frontmatter


def test_parse_frontmatter() -> None:
    assert parse_frontmatter("---\nname: a\ndescription: b\n---\nbody") == {
        "name": "a",
        "description": "b",
    }
    assert parse_frontmatter("no frontmatter") is None
    assert parse_frontmatter("---\nname: [oops\n---\nbody") is None
    assert parse_frontmatter("---\n- a list\n---\n") is None


def test_expected_name_uses_folder_or_repo() -> None:
    assert expected_name("skills/.curated/pdf/SKILL.md", "o/r") == "pdf"
    assert expected_name("SKILL.md", "deusyu/translate-book") == "translate-book"


def test_name_folder_mismatch_flagged() -> None:
    problems, flags = check_frontmatter(
        {"name": "other", "description": "d"}, "skills/pdf/SKILL.md", "o/r"
    )
    assert "does not match folder 'pdf'" in problems[0]
    assert flags == ["name-mismatch"]


def test_description_rules() -> None:
    problems, _ = check_frontmatter(
        {"name": "pdf", "description": "x" * 1025}, "skills/pdf/SKILL.md", "o/r"
    )
    assert "1025 characters" in problems[0]
    problems, _ = check_frontmatter({"name": "pdf"}, "skills/pdf/SKILL.md", "o/r")
    assert problems == ["frontmatter has no description"]
    ok, flags = check_frontmatter(
        {"name": "pdf", "description": "x" * 1024}, "skills/pdf/SKILL.md", "o/r"
    )
    assert ok == [] and flags == []


def test_claude_only_keys_tagged() -> None:
    for key in (
        "context",
        "agent",
        "hooks",
        "disable-model-invocation",
        "user-invocable",
        "argument-hint",
        "model",
    ):
        meta = {"name": "pdf", "description": "d", key: "x"}
        assert check_frontmatter(meta, "skills/pdf/SKILL.md", "o/r") == ([], ["claude-flavoured"])
