# Contributing

Add a skill by editing `data/skills.toml`. The README is generated and `data/status.json` is written by the verifier; never edit either by hand.

## What gets in

1. The skill is a `SKILL.md` in a public GitHub repository.
2. `python scripts/verify.py` passes for it: the repository exists and is not archived, the file is at the path, the frontmatter is valid (name matches the folder, description is at most 1,024 characters).
3. You wrote the blurb yourself, in one sentence, starting with a capital letter and ending with a period.
4. It is not sponsored and has no affiliate link.

## Entry

```toml
[[skill]]
name = "translate-book"
repo = "deusyu/translate-book"
path = "SKILL.md"
category = "writing"
blurb = "Translates whole PDF, DOCX and EPUB books with parallel subagents."
tags = ["needs-python"]      # needs-python, needs-node, needs-api-key, needs-mcp
```

`name` must equal the skill's folder name (or the repository name for a `SKILL.md` at the root).

## Check it

```bash
uv sync
uv run python scripts/validate.py
GITHUB_TOKEN=... uv run python scripts/verify.py --only owner/repo --no-write
uv run python scripts/render.py
```

Pull requests run validation, verification and a README drift check, then `awesome-lint`.
