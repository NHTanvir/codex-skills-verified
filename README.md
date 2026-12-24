# Awesome Codex Skills [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A small, vendor-neutral list of Codex skills where a bot-free CI proves every link, SKILL.md and license is real.

codex-skills-verified is an awesome list of Codex agent skills. Every entry points at a `SKILL.md` in a public GitHub repository. CI resolves each one through the GitHub API: the repository exists and is not archived, the file is at the given path, the frontmatter is valid (name matches the folder, description within 1,024 characters) and a license is detected. Entries with no commit for 12 months are tagged `stale`.

Skills that use Claude-only frontmatter keys are tagged `claude-flavoured`, so Codex users know what may not apply. Tags such as `needs-python`, `needs-node`, `needs-api-key` and `needs-mcp` say what a skill requires.

Install a skill with the line shown on its entry. The skills installer places it in `~/.agents/skills/<name>`, which Codex reads for your user, or in `.agents/skills/<name>` for one project.

**57 skills.** Every entry last verified on 2026-12-14.

## Contents

- [Documents and Files](#documents-and-files)
- [Software Development](#software-development)
- [Git and CI](#git-and-ci)
- [Deployment](#deployment)
- [Testing and Browser](#testing-and-browser)
- [Security](#security)
- [Design](#design)
- [AI and APIs](#ai-and-apis)
- [Productivity and Knowledge](#productivity-and-knowledge)
- [Audio](#audio)
- [Writing and Communication](#writing-and-communication)
- [Agent Workflow](#agent-workflow)
- [For Coding Agents](#for-coding-agents)
- [Guides](#guides)
- [What This Is Not](#what-this-is-not)

## Documents and Files

Create, read and edit PDFs, office files and notebooks.

- [docx (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/docx) - Creates, reads and edits Word documents, including tracked changes. Tags: verified, custom, needs-python, updated 2026-11-16. Install with `npx skills add anthropics/skills --skill docx -a codex -g`.
- [jupyter-notebook (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/jupyter-notebook) - Creates and edits Jupyter notebooks for experiments and tutorials from bundled templates. Tags: verified, unknown-license, needs-python, updated 2026-01-31. Install with `npx skills add openai/skills --skill jupyter-notebook -a codex -g`.
- [pdf (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/pdf) - Reads, creates and reviews PDFs, checking layout by rendering the pages. Tags: verified, unknown-license, needs-python, updated 2026-01-30. Install with `npx skills add openai/skills --skill pdf -a codex -g`.
- [pdf (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/pdf) - Extracts text and tables, merges, splits, fills forms and runs OCR on PDFs. Tags: verified, custom, needs-python, updated 2026-11-06. Install with `npx skills add anthropics/skills --skill pdf -a codex -g`.
- [pptx (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/pptx) - Builds and edits PowerPoint presentations and extracts their content. Tags: verified, custom, needs-python, needs-node, updated 2026-11-16. Install with `npx skills add anthropics/skills --skill pptx -a codex -g`.
- [xlsx (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/xlsx) - Creates and analyses spreadsheets with formulas, formatting and charts. Tags: verified, custom, needs-python, updated 2026-11-14. Install with `npx skills add anthropics/skills --skill xlsx -a codex -g`.

## Software Development

Build, review and fix code, CLIs and applications.

- [aspnet-core (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/aspnet-core) - Guides building and reviewing ASP.NET Core apps, from Blazor to Minimal APIs. Tags: verified, unknown-license, updated 2026-03-04. Install with `npx skills add openai/skills --skill aspnet-core -a codex -g`.
- [chatgpt-apps (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/chatgpt-apps) - Builds ChatGPT Apps SDK apps that pair an MCP server with a widget interface. Tags: verified, unknown-license, needs-node, needs-mcp, updated 2026-03-02. Install with `npx skills add openai/skills --skill chatgpt-apps -a codex -g`.
- [cli-creator (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/cli-creator) - Builds a composable command line tool from API docs, an OpenAPI spec or a script. Tags: verified, unknown-license, updated 2026-04-10. Install with `npx skills add openai/skills --skill cli-creator -a codex -g`.
- [frontend-design (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design) - Produces distinctive, production-grade front-end interfaces and avoids generic styling. Tags: verified, custom, updated 2026-09-03. Install with `npx skills add anthropics/skills --skill frontend-design -a codex -g`.
- [web-artifacts-builder (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/web-artifacts-builder) - Builds multi-component web artifacts with React, Tailwind and shadcn components. Tags: verified, stale, custom, needs-node, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill web-artifacts-builder -a codex -g`.

## Git and CI

Pull requests, review comments and failing checks.

- [gh-address-comments (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/gh-address-comments) - Works through review and issue comments on the current branch's pull request with gh. Tags: verified, unknown-license, updated 2025-12-19. Install with `npx skills add openai/skills --skill gh-address-comments -a codex -g`.
- [gh-fix-ci (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/gh-fix-ci) - Inspects failing GitHub Actions checks, summarises the failure and drafts a fix plan. Tags: verified, unknown-license, updated 2026-01-30. Install with `npx skills add openai/skills --skill gh-fix-ci -a codex -g`.
- [yeet (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/yeet) - Stages, commits, pushes and opens a pull request in one flow when you ask for it. Tags: verified, unknown-license, updated 2026-05-18. Install with `npx skills add openai/skills --skill yeet -a codex -g`.

## Deployment

Ship an application to a hosting platform.

- [cloudflare-deploy (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/cloudflare-deploy) - Deploys apps and infrastructure to Cloudflare Workers, Pages and related services. Tags: verified, unknown-license, needs-api-key, updated 2026-02-02. Install with `npx skills add openai/skills --skill cloudflare-deploy -a codex -g`.
- [netlify-deploy (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/netlify-deploy) - Deploys and links web projects on Netlify with its command line tool. Tags: verified, unknown-license, needs-node, needs-api-key, updated 2026-02-02. Install with `npx skills add openai/skills --skill netlify-deploy -a codex -g`.
- [render-deploy (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/render-deploy) - Deploys to Render by generating a render.yaml Blueprint from your codebase. Tags: verified, unknown-license, needs-api-key, updated 2026-02-02. Install with `npx skills add openai/skills --skill render-deploy -a codex -g`.
- [vercel-deploy (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/vercel-deploy) - Deploys applications and websites to Vercel and returns the link. Tags: verified, unknown-license, needs-node, needs-api-key, updated 2026-02-21. Install with `npx skills add openai/skills --skill vercel-deploy -a codex -g`.

## Testing and Browser

Drive a real browser, capture screens and debug interfaces.

- [playwright (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/playwright) - Automates a real browser from the terminal for forms, snapshots and data extraction. Tags: verified, unknown-license, needs-node, updated 2026-02-06. Install with `npx skills add openai/skills --skill playwright -a codex -g`.
- [playwright-interactive (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/playwright-interactive) - Keeps a persistent browser or Electron session open for fast interface debugging. Tags: verified, unknown-license, needs-node, updated 2026-03-11. Install with `npx skills add openai/skills --skill playwright-interactive -a codex -g`.
- [screenshot (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/screenshot) - Captures the full screen, a window or a pixel region of the desktop. Tags: verified, unknown-license, needs-python, updated 2026-01-30. Install with `npx skills add openai/skills --skill screenshot -a codex -g`.
- [webapp-testing (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/webapp-testing) - Tests local web applications with Playwright and captures screenshots and logs. Tags: verified, stale, custom, needs-python, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill webapp-testing -a codex -g`.

## Security

Review code for security problems and model threats.

- [security-best-practices (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/security-best-practices) - Reviews code against language and framework security best practices on request. Tags: verified, unknown-license, updated 2026-02-02. Install with `npx skills add openai/skills --skill security-best-practices -a codex -g`.
- [security-ownership-map (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/security-ownership-map) - Maps who owns sensitive code from git history and computes bus factor. Tags: verified, unknown-license, needs-python, updated 2026-02-02. Install with `npx skills add openai/skills --skill security-ownership-map -a codex -g`.
- [security-threat-model (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/security-threat-model) - Builds a repository-based threat model with trust boundaries and abuse paths. Tags: verified, unknown-license, updated 2026-02-02. Install with `npx skills add openai/skills --skill security-threat-model -a codex -g`.

## Design

Turn designs into code and create visual work.

- [algorithmic-art (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/algorithmic-art) - Creates generative art with p5.js, seeded randomness and interactive controls. Tags: verified, stale, custom, needs-node, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill algorithmic-art -a codex -g`.
- [canvas-design (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/canvas-design) - Creates posters and visual art as PNG or PDF files. Tags: verified, stale, custom, needs-python, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill canvas-design -a codex -g`.
- [figma-implement-design (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/figma-implement-design) - Turns Figma designs into production code with close visual fidelity. Tags: verified, unknown-license, needs-mcp, updated 2026-03-24. Install with `npx skills add openai/skills --skill figma-implement-design -a codex -g`.
- [theme-factory (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/theme-factory) - Applies one of ten ready-made themes to slides, docs and pages. Tags: verified, stale, custom, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill theme-factory -a codex -g`.
- [web-design-guidelines (vercel-labs/agent-skills)](https://github.com/vercel-labs/agent-skills/tree/HEAD/skills/web-design-guidelines) - Reviews interface code against web design and accessibility guidelines. Tags: verified, unknown-license, updated 2026-11-09. Install with `npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a codex -g`.

## AI and APIs

Build with model APIs, MCP and agent tooling.

- [lab-result-interpreter (healthvietnam/healthvietnam.com)](https://github.com/healthvietnam/healthvietnam.com/tree/HEAD/skills/lab-result-interpreter) - Interprets blood panels, SI/US units, and 60 clinical calculators via zero-auth Health Vietnam Remote MCP. Tags: verified, unknown-license, needs-mcp, updated 2026-12-21. Install with `npx skills add healthvietnam/healthvietnam.com --skill lab-result-interpreter -a codex -g`.
- [mcp-builder (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/mcp-builder) - Guides creating high-quality MCP servers in Python or TypeScript. Tags: verified, custom, needs-node, needs-python, updated 2026-10-28. Install with `npx skills add anthropics/skills --skill mcp-builder -a codex -g`.
- [migrate-to-codex (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/migrate-to-codex) - Moves instruction files, skills, agents and MCP config into Codex files. Tags: verified, unknown-license, updated 2026-05-01. Install with `npx skills add openai/skills --skill migrate-to-codex -a codex -g`.
- [openai-docs (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/openai-docs) - Answers questions about building with OpenAI products using current official docs. Tags: verified, unknown-license, updated 2026-06-17. Install with `npx skills add openai/skills --skill openai-docs -a codex -g`.
- [sea-multilingual-health-navigator (healthvietnam/healthvietnam.com)](https://github.com/healthvietnam/healthvietnam.com/tree/HEAD/skills/sea-multilingual-health-navigator) - Navigates 28 clinical specialties, 60 tools, 52 health quizzes, and methodology hubs across 8 SEA languages. Tags: verified, unknown-license, needs-mcp, updated 2026-12-21. Install with `npx skills add healthvietnam/healthvietnam.com --skill sea-multilingual-health-navigator -a codex -g`.
- [skill-creator (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/skill-creator) - Helps create, test and improve skills. Tags: verified, unknown-license, needs-python, updated 2026-03-06. Install with `npx skills add anthropics/skills --skill skill-creator -a codex -g`.
- [slack-gif-creator (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/slack-gif-creator) - Creates animated GIFs sized and optimised for Slack. Tags: verified, stale, custom, needs-python, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill slack-gif-creator -a codex -g`.

## Productivity and Knowledge

Project trackers, notes and meetings.

- [linear (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/linear) - Reads, creates and updates issues, projects and workflows in Linear. Tags: verified, unknown-license, needs-mcp, updated 2026-01-31. Install with `npx skills add openai/skills --skill linear -a codex -g`.
- [maternal-and-family-wellness (healthvietnam/healthvietnam.com)](https://github.com/healthvietnam/healthvietnam.com/tree/HEAD/skills/maternal-and-family-wellness) - Supports pregnancy, pediatric dosing, Vietnam vaccines, BP tracking, and senior fall screening across 8 languages. Tags: verified, unknown-license, needs-mcp, updated 2026-12-21. Install with `npx skills add healthvietnam/healthvietnam.com --skill maternal-and-family-wellness -a codex -g`.
- [medical-qa-research (healthvietnam/healthvietnam.com)](https://github.com/healthvietnam/healthvietnam.com/tree/HEAD/skills/medical-qa-research) - Answers clinical, medication, herb-drug, and Vietnam facility questions across 8 languages via Health Vietnam MCP. Tags: verified, unknown-license, needs-mcp, updated 2026-12-21. Install with `npx skills add healthvietnam/healthvietnam.com --skill medical-qa-research -a codex -g`.
- [notion-knowledge-capture (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/notion-knowledge-capture) - Turns chats and notes into structured Notion pages such as wiki entries and FAQs. Tags: verified, unknown-license, needs-mcp, updated 2025-12-19. Install with `npx skills add openai/skills --skill notion-knowledge-capture -a codex -g`.
- [notion-meeting-intelligence (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/notion-meeting-intelligence) - Prepares agendas and pre-reads from Notion context and research. Tags: verified, unknown-license, needs-mcp, updated 2025-12-19. Install with `npx skills add openai/skills --skill notion-meeting-intelligence -a codex -g`.
- [nutrition-and-diet-planner (healthvietnam/healthvietnam.com)](https://github.com/healthvietnam/healthvietnam.com/tree/HEAD/skills/nutrition-and-diet-planner) - Plans WHO Asia-Pacific BMI, TDEE, protein, sodium, and supplement upper-limit targets using clinical MCP tools. Tags: verified, unknown-license, needs-mcp, updated 2026-12-21. Install with `npx skills add healthvietnam/healthvietnam.com --skill nutrition-and-diet-planner -a codex -g`.
- [sentry (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/sentry) - Inspects Sentry issues and recent production errors with read-only queries. Tags: verified, unknown-license, needs-api-key, updated 2026-04-08. Install with `npx skills add openai/skills --skill sentry -a codex -g`.

## Audio

Speech generation and transcription.

- [speech (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/speech) - Generates narration and voiceover with the OpenAI Audio API. Tags: verified, unknown-license, needs-python, needs-api-key, updated 2026-01-30. Install with `npx skills add openai/skills --skill speech -a codex -g`.
- [transcribe (openai/skills)](https://github.com/openai/skills/tree/HEAD/skills/.curated/transcribe) - Transcribes audio to text with optional speaker labels. Tags: verified, unknown-license, needs-python, needs-api-key, updated 2026-01-31. Install with `npx skills add openai/skills --skill transcribe -a codex -g`.

## Writing and Communication

Co-author documents, write internal updates and keep a brand voice.

- [brand-guidelines (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/brand-guidelines) - Applies a brand's colours and typography to documents and artifacts. Tags: verified, stale, custom, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill brand-guidelines -a codex -g`.
- [doc-coauthoring (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/doc-coauthoring) - Guides a structured workflow for co-authoring documents, specs and proposals. Tags: verified, stale, unknown-license, updated 2025-12-04. Install with `npx skills add anthropics/skills --skill doc-coauthoring -a codex -g`.
- [internal-comms (anthropics/skills)](https://github.com/anthropics/skills/tree/HEAD/skills/internal-comms) - Writes internal updates such as status reports, newsletters and FAQs. Tags: verified, stale, custom, updated 2025-12-01. Install with `npx skills add anthropics/skills --skill internal-comms -a codex -g`.

## Agent Workflow

Process skills that change how an agent plans, tests and reviews its work.

- [brainstorming (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/brainstorming) - Explores intent and design before any creative or feature work begins. Tags: verified, MIT, updated 2026-12-12. Install with `npx skills add obra/superpowers --skill brainstorming -a codex -g`.
- [requesting-code-review (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/requesting-code-review) - Reviews finished work against requirements before it is merged. Tags: verified, MIT, updated 2026-12-12. Install with `npx skills add obra/superpowers --skill requesting-code-review -a codex -g`.
- [systematic-debugging (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/systematic-debugging) - Finds root causes before proposing fixes for bugs and failing tests. Tags: verified, MIT, updated 2026-12-12. Install with `npx skills add obra/superpowers --skill systematic-debugging -a codex -g`.
- [test-driven-development (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/test-driven-development) - Writes the failing test first, then the code that makes it pass. Tags: verified, MIT, updated 2026-09-19. Install with `npx skills add obra/superpowers --skill test-driven-development -a codex -g`.
- [using-git-worktrees (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/using-git-worktrees) - Creates isolated git worktrees for feature work. Tags: verified, MIT, updated 2026-12-12. Install with `npx skills add obra/superpowers --skill using-git-worktrees -a codex -g`.
- [verification-before-completion (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/verification-before-completion) - Requires running the checks and reading the output before claiming work is done. Tags: verified, MIT, updated 2026-07-24. Install with `npx skills add obra/superpowers --skill verification-before-completion -a codex -g`.
- [writing-plans (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/writing-plans) - Turns a spec into a step-by-step implementation plan before touching code. Tags: verified, MIT, updated 2026-12-12. Install with `npx skills add obra/superpowers --skill writing-plans -a codex -g`.
- [writing-skills (obra/superpowers)](https://github.com/obra/superpowers/tree/HEAD/skills/writing-skills) - Guides creating and testing new skills before you deploy them. Tags: verified, MIT, updated 2026-12-12. Install with `npx skills add obra/superpowers --skill writing-skills -a codex -g`.

## For Coding Agents

```
To pick a Codex skill, read data/skills.toml (fields: name, repo, path, category, blurb, tags) and data/status.json (verified, license, last_commit, flags).
Prefer verified = true and no "claude-flavoured" flag; install with the entry's install line.
Never install entries tagged needs-api-key without asking the user.
```

## Guides

- [Install a skill in Codex](https://github.com/NHTanvir/codex-skills-verified/blob/main/docs/install-a-skill-in-codex.md) - The one-line install and the manual way.
- [Where Codex loads skills from](https://github.com/NHTanvir/codex-skills-verified/blob/main/docs/where-codex-loads-skills.md) - Folders for one project or for you.
- [Claude skills in Codex](https://github.com/NHTanvir/codex-skills-verified/blob/main/docs/claude-skills-in-codex.md) - Which Claude skills work in Codex.
- [Why a skill is marked claude-flavoured](https://github.com/NHTanvir/codex-skills-verified/blob/main/docs/claude-flavoured.md) - The keys that flag an entry.
- [Submit a skill](https://github.com/NHTanvir/codex-skills-verified/blob/main/docs/submit-a-skill.md) - How to add an entry.
- [Compared with other lists](https://github.com/NHTanvir/codex-skills-verified/blob/main/docs/comparison.md) - An honest comparison.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Edit `data/skills.toml` only; the README is generated by `python scripts/render.py` and status data by `python scripts/verify.py`.

## What This Is Not

Not a website or catalog app, and it does not host or copy skill files. No bots, auto-merge or sponsored placements. It does not run skills in Codex: "tested in Codex" stays a manual, dated claim.
