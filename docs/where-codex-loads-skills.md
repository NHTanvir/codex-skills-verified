# Where does Codex load skills from?

Codex looks in two places for a folder of skills:

- `~/.agents/skills/` for your user, available in every project.
- `.agents/skills/` in a project, found by searching from the working directory up to the project root.

Each skill is a folder containing a `SKILL.md`. The folder name should equal the `name` in the file's frontmatter. The same `.agents/skills` project folder is shared by several other agents that follow the Agent Skills layout, so one install can serve more than one tool.
