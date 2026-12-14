# Which Claude skills work in Codex?

A skill is a folder with a `SKILL.md`, and Codex and Claude both read that format. Most skills that use only `name` and `description` and plain instructions work in both.

A skill may not work as written when it:

- uses Claude-only frontmatter keys (see [claude-flavoured](claude-flavoured.md)),
- tells the agent to call a tool that only Claude has, or
- depends on a plugin, hook or subagent feature that Codex does not provide.

Skills in this list that use none of the Claude-only keys carry no `claude-flavoured` tag. They are not run in Codex by CI, so treat the tag as a check on the file, not a guarantee.
