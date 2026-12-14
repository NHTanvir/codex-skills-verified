# Awesome Codex Skills [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A small, vendor-neutral list of Codex skills where a bot-free CI proves every link, SKILL.md and license is real.

codex-skills-verified is an awesome list of Codex agent skills. Every entry points at a `SKILL.md` in a public GitHub repository. CI resolves each one through the GitHub API: the repository exists and is not archived, the file is at the given path, the frontmatter is valid (name matches the folder, description within 1,024 characters) and a license is detected. Entries with no commit for 12 months are tagged `stale`.

Skills that use Claude-only frontmatter keys are tagged `claude-flavoured`, so Codex users know what may not apply. Tags such as `needs-python`, `needs-node`, `needs-api-key` and `needs-mcp` say what a skill requires.

Install a skill with the line shown on its entry. The skills installer places it in `~/.agents/skills/<name>`, which Codex reads for your user, or in `.agents/skills/<name>` for one project.
