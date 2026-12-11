# Hackathon Project Factory

A reusable, IDE-aware prompt and skill system for taking a hackathon idea from problem statement to a working, tested, deployable product and a presentation-ready submission.

It is designed for **Google Antigravity, Cursor, and Claude Code**. The same project brief, engineering standards, and canonical skills are shared across tools, with thin tool-specific adapters.

## What this repository provides

- A master orchestration prompt for the complete hackathon lifecycle.
- Separate prompts for project planning, frontend, backend, AI/ML, integration, QA, deployment, and PowerPoint generation.
- A common `AGENTS.md` instruction file.
- IDE-specific instructions for Antigravity, Cursor, and Claude Code.
- Reusable `SKILL.md` workflows for architecture, UI/UX, backend APIs, databases, GitHub, testing, security, deployment, presentations, and judging.
- GitHub templates for issues and pull requests, plus a sample CI workflow.
- A project brief template, acceptance-criteria template, API contract template, demo script template, and presentation outline.
- A skill-sync script that mirrors canonical skills into native Cursor and Claude Code locations.

## Quick start

### 1. Clone this repository

```bash
git clone https://github.com/navin-oss/hackathon-project-factory.git
cd hackathon-project-factory
```

### 2. Fill in your project brief

Copy `templates/PROJECT_BRIEF.md` to your actual project workspace as `PROJECT_BRIEF.md` and fill in the known details. You can leave unknown choices blank and ask your AI agent to recommend them.

At minimum, provide:

- Hackathon problem statement and theme
- Target users and the problem being solved
- Required features and constraints
- Team size, deadline, and judging criteria
- Required technologies, if any
- Whether AI/ML, hardware, APIs, or external services are required

### 3. Synchronize skills

Run this once after cloning or whenever you add/update canonical skills:

```bash
python scripts/sync_skills.py
```

This copies skills from `.agents/skills/` into `.cursor/skills/` and `.claude/skills/`. Antigravity reads the canonical `.agents/skills/` directory directly.

### 4. Open the repository in your coding tool

- **Google Antigravity:** open this folder as the workspace. Use `ide-prompts/ANTIGRAVITY.md`.
- **Cursor:** open this folder in Agent mode. Use `ide-prompts/CURSOR.md`.
- **Claude Code:** run `claude` from this folder. Use `ide-prompts/CLAUDE_CODE.md`.

Paste the matching prompt. Then provide the path to `PROJECT_BRIEF.md`.

### 5. Build in stages

Do not ask the agent to generate every file in one uncontrolled pass. Let it inspect the brief, propose the architecture, get approval for major choices, and then implement vertical slices in this order:

1. Requirements and system architecture
2. UI design system and frontend shell
3. Backend, database, and API contracts
4. One complete end-to-end user journey
5. AI/ML or external integrations
6. Testing, accessibility, security, and performance
7. Deployment and observability
8. README, demo script, and PowerPoint deck

The master prompt instructs the agent to continue through all stages, but to work in verifiable milestones and maintain a progress log.

## Recommended prompt entry points

| Goal | Prompt |
|---|---|
| Build the full project | `MASTER_PROMPT.md` |
| Plan before coding | `prompts/01_PROJECT_PLANNER.md` |
| Frontend only | `prompts/02_FRONTEND_ENGINEERING.md` |
| Backend only | `prompts/03_BACKEND_ENGINEERING.md` |
| AI/ML feature | `prompts/04_AI_ML_INTEGRATION.md` |
| Connect frontend and backend | `prompts/05_INTEGRATION_AND_QA.md` |
| Generate PPTX and pitch assets | `prompts/06_PRESENTATION_AND_PITCH.md` |
| Deploy the application | `prompts/07_DEPLOYMENT.md` |
| Review like a hackathon judge | `prompts/08_JUDGE_REVIEW.md` |

## Important operating rules

1. **The project brief is the source of truth.** Do not silently invent features, users, integrations, benchmark results, or capabilities.
2. **Research changing APIs and platform instructions.** Check official documentation when using unfamiliar or version-sensitive dependencies.
3. **Build a working vertical slice early.** A small working product is better than a large unfinished scaffold.
4. **Use real integration, not fake buttons.** Every visible primary action must work or be clearly marked as a planned feature.
5. **Never expose secrets.** Keep credentials in local environment variables; commit `.env.example`, never real `.env` files.
6. **Do not fabricate proof.** Never invent deployment URLs, test results, GitHub badges, user numbers, model accuracy, or judge feedback.
7. **Ask before irreversible actions.** Do not push, deploy, delete resources, change billing, or modify external services without explicit approval.
8. **Keep the human in control.** Present important trade-offs and request approval for architecture, paid services, data collection, or risky operations.

## Repository map

```text
.
├── README.md
├── MASTER_PROMPT.md
├── AGENTS.md
├── CLAUDE.md
├── PROJECT_PROGRESS.md
├── ide-prompts/
│   ├── ANTIGRAVITY.md
│   ├── CURSOR.md
│   └── CLAUDE_CODE.md
├── prompts/
│   ├── 01_PROJECT_PLANNER.md
│   ├── 02_FRONTEND_ENGINEERING.md
│   ├── 03_BACKEND_ENGINEERING.md
│   ├── 04_AI_ML_INTEGRATION.md
│   ├── 05_INTEGRATION_AND_QA.md
│   ├── 06_PRESENTATION_AND_PITCH.md
│   ├── 07_DEPLOYMENT.md
│   └── 08_JUDGE_REVIEW.md
├── .agents/skills/             # Canonical, portable Agent Skills
├── .agents/rules/              # Antigravity-specific workspace rules
├── .cursor/rules/              # Cursor .mdc rules
├── .cursor/skills/             # Synced Cursor skills
├── .claude/skills/             # Synced Claude Code skills
├── templates/
│   ├── PROJECT_BRIEF.md
│   ├── ACCEPTANCE_CRITERIA.md
│   ├── API_CONTRACT.md
│   ├── DEMO_SCRIPT.md
│   ├── PRESENTATION_OUTLINE.md
│   ├── PROJECT_README_TEMPLATE.md
│   └── github/
└── scripts/
    ├── sync_skills.py
    └── validate_factory.py
```

## Official tool documentation

- [Google Antigravity — Rules and workflows](https://antigravity.google/docs/rules-workflows/)
- [Google Antigravity — Agent Skills](https://antigravity.google/docs/skills/)
- [Google Antigravity — Prompting](https://antigravity.google/docs/learn/prompting/)
- [Cursor — Agent best practices](https://cursor.com/blog/agent-best-practices)
- [Claude Code — Skills](https://code.claude.com/docs/en/skills)
- [Claude Code — Memory and project instructions](https://code.claude.com/docs/en/memory)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [GitHub — Pull request standardization](https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests)

Tool support and file discovery can change between releases. Check the linked official docs if a skill or rule is not being detected.

## Copy-paste starter (60 seconds)

1. Fill in `PROJECT_BRIEF.md` (copy from `templates/PROJECT_BRIEF.md`).
2. Open this folder in **Google Antigravity**, **Cursor**, or **Claude Code**.
3. Paste the matching starter from `ide-prompts/` — or paste `MASTER_PROMPT.md` directly.
4. Approve the architecture/milestone plan, then let the agent build in stages and verify each stage.

Students: you do not need all 14 skills at once. The agent picks the skill that matches the current phase (planning, frontend, backend, AI/ML, testing, deployment, slides, judging).

## Author

Built by [Navin Karavade](https://github.com/navin-oss) — AI/ML & backend-focused engineer. Contributions welcome; see `CONTRIBUTING.md`.

## License

MIT — see `LICENSE`. Projects you build with this toolkit are yours; guidance on choosing their licence is in `templates/LICENSE_DECISION.md`.
