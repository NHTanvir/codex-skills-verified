# How do I submit a skill?

Open an issue with the **Add skill** form, or send a pull request that adds an entry to `data/skills.toml`. The entry format and rules are in [CONTRIBUTING.md](../CONTRIBUTING.md).

Before you submit, run the verifier on your entry:

```bash
GITHUB_TOKEN=... uv run python scripts/verify.py --only owner/repo --no-write
```

A skill is accepted when the repository is public and not archived, the `SKILL.md` is at the given path, its name matches its folder and its description is at most 1,024 characters.
