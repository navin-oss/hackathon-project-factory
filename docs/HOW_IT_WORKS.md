# How It Works

This is not one giant prompt. It is a shared instruction system:

1. **Brief** (`PROJECT_BRIEF.md`) — the single source of truth for your hackathon.
2. **Master prompt** (`MASTER_PROMPT.md`) — orchestrates the full lifecycle in verifiable milestones.
3. **Stage prompts** (`prompts/01`–`08`) — copy-paste prompts when you only need one phase.
4. **Skills** (`.agents/skills/`, 15 canonical `SKILL.md` files) — reusable specialist workflows: discovery, architecture, frontend, backend, database, AI/ML, GitHub, QA, security, deployment, presentation, demo, judge review, documentation, resource discovery.
5. **IDE adapters** — Antigravity reads `.agents/skills/` + `.agents/rules/`; Cursor uses `.cursor/rules/` + `.cursor/skills/`; Claude Code uses `CLAUDE.md` + `.claude/skills/`. `scripts/sync_skills.py` mirrors canonical skills into the Cursor/Claude locations so every tool follows identical standards.
6. **Templates** — brief, acceptance criteria, API contract, demo script, presentation outline, README, architecture, decision log.
7. **Resource Hub** (`docs/RESOURCE_HUB.md` + `resources/`) — 153 curated tools in 13 categories with official links, a searchable portal (`resources/index.html`), starter stack recipes, and a machine-readable catalog (`resources/TOOLS_CATALOG.json`) the agent reads before proposing external services.
8. **Validation** — `scripts/validate_factory.py` checks structure and skill sync; CI runs it on every push/PR.

Typical flow: fill brief -> paste IDE starter -> approve plan -> build vertical slice -> integrate + test -> deploy (with approval) -> README/demo/PPTX -> judge review -> submit.
