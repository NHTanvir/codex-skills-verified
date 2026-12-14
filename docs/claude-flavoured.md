# Why is a skill marked claude-flavoured?

The verifier tags a skill `claude-flavoured` when its frontmatter has a key that is specific to Claude: `context`, `agent`, `hooks`, `disable-model-invocation`, `user-invocable`, `argument-hint` or `model`.

The tag means "may not apply in Codex", not "broken". Read the skill, and remove or ignore the Claude-only keys if the rest of the instructions work for you. Skills without those keys have no tag.
