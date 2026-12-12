# Claude Code Project Instructions

Read and follow `AGENTS.md` — it is the shared instruction set for every AI coding agent in this repository.

- Project source of truth: `PROJECT_BRIEF.md` (copy from `templates/PROJECT_BRIEF.md` and fill it in).
- End-to-end workflow: `MASTER_PROMPT.md`.
- Skills: `.claude/skills/` (mirrored from canonical `.agents/skills/` by `python scripts/sync_skills.py`). Load the skill matching the current phase before starting that phase.
- Stage prompts: `prompts/01`–`08`, plus `prompts/09_RESOURCE_SELECTION.md` for tool/stack choice.
- Resource Hub: `docs/RESOURCE_HUB.md` and `resources/TOOLS_CATALOG.json` — consult before proposing external APIs, databases, AI providers, or deployment platforms. Starter prompt: `ide-prompts/CLAUDE_CODE.md`.
- Never invent features, metrics, URLs, or test results. Never commit secrets. Ask before pushing, deploying publicly, deleting data, or creating paid resources.
- Update `PROJECT_PROGRESS.md` after every milestone with exact commands and actual results.
