# Claude Code — Starter Prompt

Run `claude` from this repository root. Project instructions live in `CLAUDE.md` / `AGENTS.md`; run `python scripts/sync_skills.py` once so skills are mirrored into `.claude/skills/`. Fill in `PROJECT_BRIEF.md` first, then paste:

```text
Read AGENTS.md, PROJECT_BRIEF.md, and the skills in .claude/skills/ that match each phase of work. Follow MASTER_PROMPT.md end to end: understand the problem, propose architecture and milestones for my approval, then build in verifiable stages — frontend, backend, database, AI/ML if required, integration tests, deployment preparation, README, demo script, and an editable PowerPoint deck with speaker notes.

Rules: the brief is the source of truth; never invent features, metrics, deployment URLs, or test results; never commit secrets; ask before pushing, deploying publicly, deleting data, or creating paid resources; update PROJECT_PROGRESS.md after every milestone with exact commands and actual results.

Start by inspecting the repository and PROJECT_BRIEF.md, then show me your understanding, architecture proposal, assumptions, and milestone plan.
```

Official docs: https://code.claude.com/docs/en/skills and https://code.claude.com/docs/en/memory
