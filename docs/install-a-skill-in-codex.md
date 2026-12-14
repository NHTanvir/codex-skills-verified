# How do I install a skill in Codex?

Every entry in the list has an install line. For a user-level install:

```bash
npx skills add openai/skills --skill pdf -a codex -g
```

`-a codex` targets Codex, `-g` installs for your user instead of the current project, and `--skill` picks one skill from a repository that holds many. Use `--list` to see what a repository offers.

To install by hand, copy the skill's folder (the one that holds `SKILL.md`) to `~/.agents/skills/<name>` for your user, or `.agents/skills/<name>` inside a project. Restart Codex afterwards.

Check the entry's tags first: `needs-api-key` means it calls a paid or authenticated service, and `needs-mcp` means it expects an MCP server to be configured.
