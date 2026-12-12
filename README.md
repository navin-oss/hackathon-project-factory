<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=230&section=header&text=Hackathon%20Project%20Factory&fontSize=44&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Clone%20it.%20Paste%20one%20prompt.%20Ship%20it.&descSize=18&descAlignY=58" alt="Hackathon Project Factory banner" width="100%"/>

</div>

<div align="center">

# 🏭 Hackathon Project Factory

### Clone it. Paste one prompt. Ship a complete hackathon project — code, tests, deployment, demo, and slides.

An AI-powered hackathon development toolkit for **Google Antigravity**, **Cursor**, and **Claude Code**.
One shared instruction system: a master prompt, 8 stage prompts, 15 reusable agent skills, and a 153-tool Resource Hub —
so every AI tool builds to the same standard, instead of one giant prompt trying to do everything.

[![Validate factory](https://github.com/navin-oss/hackathon-project-factory/actions/workflows/validate.yml/badge.svg)](https://github.com/navin-oss/hackathon-project-factory/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/navin-oss/hackathon-project-factory?style=social)](https://github.com/navin-oss/hackathon-project-factory/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/navin-oss/hackathon-project-factory?style=social)](https://github.com/navin-oss/hackathon-project-factory/network/members)

![Google Antigravity](https://img.shields.io/badge/Google%20Antigravity-supported-4285F4?logo=google&logoColor=white)
![Cursor](https://img.shields.io/badge/Cursor-supported-000000?logo=cursor&logoColor=white)
![Claude Code](https://img.shields.io/badge/Claude%20Code-supported-D97757?logo=anthropic&logoColor=white)
![Skills](https://img.shields.io/badge/agent%20skills-15-8A2BE2)
![Resources](https://img.shields.io/badge/resource%20hub-153%20tools-2563eb)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**[⚡ Quick Start](#-quick-start-60-seconds)** ·
**[🧠 The 15 Skills](#-the-15-skills)** ·
**[🧰 Resource Hub](resources/RESOURCE_HUB.md)** ·
**[📋 Stage Prompts](#-copy-paste-stage-prompts)** ·
**[🗂️ Repo Map](#-repository-map)** ·
**[❓ FAQ](#-faq)**

</div>

---

## 🤔 Why this exists

Every hackathon team asks an AI to "build my project" — and gets a pretty scaffold with dead buttons,
fake data, no tests, and slides invented at 3 AM.

This factory fixes the workflow, not just the prompt:

| ❌ One giant prompt | ✅ Hackathon Project Factory |
|---|---|
| Agent guesses your requirements | 📄 A project brief is the single source of truth |
| Everything generated in one uncontrolled pass | 🪜 Verifiable milestones, one vertical slice first |
| Frontend and backend drift apart | 🔌 API contract agreed before parallel work |
| "AI-powered" with invented accuracy | 🤖 AI only where it helps, measured, with fallbacks |
| Slides full of fake metrics | 📊 Editable PPTX from your *real* screenshots and facts |
| Works in one tool only | 🔀 Same skills in Antigravity, Cursor, and Claude Code |

> **The rule that runs through everything:** never invent features, metrics, deployment URLs,
> or test results. If it isn't verified, it isn't claimed.

---

## ⚡ Quick start (60 seconds)

```bash
git clone https://github.com/navin-oss/hackathon-project-factory.git
cd hackathon-project-factory
```

**1. Fill in your brief** — copy the template and add your problem statement, judging criteria, and deadline.
Leave unknowns blank; the agent will recommend defaults instead of inventing facts.

```bash
# macOS / Linux
cp templates/PROJECT_BRIEF.md PROJECT_BRIEF.md

# Windows PowerShell
Copy-Item .\templates\PROJECT_BRIEF.md .\PROJECT_BRIEF.md
```

**2. Sync the skills** into Cursor / Claude Code locations (Antigravity reads the canonical folder directly):

```bash
python scripts/sync_skills.py     # Windows: py .\scripts\sync_skills.py
python scripts/validate_factory.py
```

**3. Open the folder in your AI tool and paste the matching starter prompt:**

| Tool | Open | Paste |
|---|---|---|
| 🛰️ **Google Antigravity** | This folder as workspace | [`ide-prompts/ANTIGRAVITY.md`](ide-prompts/ANTIGRAVITY.md) |
| 🖱️ **Cursor** | This folder, Agent mode | [`ide-prompts/CURSOR.md`](ide-prompts/CURSOR.md) |
| 🤖 **Claude Code** | Run `claude` in this folder | [`ide-prompts/CLAUDE_CODE.md`](ide-prompts/CLAUDE_CODE.md) |

**4. Approve the plan, then let it build in stages.** That's it — the agent picks the right skill for each phase.

> 💡 New here? Read the filled-in [example brief](examples/EXAMPLE_PROJECT_BRIEF.md) first to see what "good" looks like.

---

## 🔄 How it works

```mermaid
flowchart LR
    A["📄 PROJECT_BRIEF.md<br/>problem · users · rubric"] --> B["🧭 Master Prompt<br/>plan + architecture"]
    B --> C["🎨 Frontend"]
    B --> D["⚙️ Backend + DB"]
    B --> E["🤖 AI/ML<br/>(only if it helps)"]
    C --> F["🔗 Integration + QA<br/>real end-to-end test"]
    D --> F
    E --> F
    F --> G["🚀 Deployment"]
    F --> H["📊 PPTX + Demo Script"]
    G --> I["🏆 Judge Review"]
    H --> I
```

Not one mega-prompt — a **shared instruction system**:

- 📄 **Brief** — the single source of truth for your hackathon
- 🧭 **[Master prompt](MASTER_PROMPT.md)** — orchestrates the full lifecycle in milestones
- 📋 **Stage prompts** — copy-paste prompts when you only need one phase
- 🧠 **Skills** — 15 specialist `SKILL.md` workflows the agent loads per phase
- 🧰 **[Resource Hub](resources/RESOURCE_HUB.md)** — 153 curated tools in 13 categories plus copy-one starter stacks, so the agent picks tools from evidence, not memory
- 🔀 **IDE adapters** — thin native layers so Antigravity, Cursor, and Claude Code follow identical standards
- ✅ **Validation** — a script + CI that checks structure and skill sync on every push


---

## 🧠 The 15 skills

Each skill is a self-contained `SKILL.md` with inputs, workflow, deliverables, quality checks, and guardrails.
Canonical copies live in [`.agents/skills/`](.agents/skills/) and are mirrored to `.cursor/skills/` and `.claude/skills/`.

| # | Skill | What it does |
|---|---|---|
| 1 | 🔍 [`project-discovery`](.agents/skills/project-discovery/SKILL.md) | Problem, users, scope, acceptance criteria |
| 2 | 🏗️ [`system-architecture`](.agents/skills/system-architecture/SKILL.md) | Components, data flow, API contracts, decisions |
| 3 | 🎨 [`frontend-design`](.agents/skills/frontend-design/SKILL.md) | Design system, responsive + accessible UI, real states |
| 4 | ⚙️ [`backend-engineering`](.agents/skills/backend-engineering/SKILL.md) | APIs, auth, validation, business logic |
| 5 | 🗄️ [`database-design`](.agents/skills/database-design/SKILL.md) | Schema, migrations, indexes, demo data |
| 6 | 🤖 [`ai-ml-integration`](.agents/skills/ai-ml-integration/SKILL.md) | Model choice, evaluation, cost, fallbacks |
| 7 | 🐙 [`github-workflow`](.agents/skills/github-workflow/SKILL.md) | Branches, commits, issues, PRs, CI |
| 8 | 🧪 [`qa-testing`](.agents/skills/qa-testing/SKILL.md) | Unit / integration / e2e, honest test reporting |
| 9 | 🔐 [`security-review`](.agents/skills/security-review/SKILL.md) | Secrets, auth, dependencies, privacy |
| 10 | 🚀 [`deployment`](.agents/skills/deployment/SKILL.md) | Hosting, env vars, health checks, rollback |
| 11 | 📊 [`presentation-deck`](.agents/skills/presentation-deck/SKILL.md) | Editable PPTX, speaker notes, slide QA |
| 12 | 🎤 [`hackathon-demo`](.agents/skills/hackathon-demo/SKILL.md) | Demo script, rehearsal, fallback plan |
| 13 | 🏆 [`judge-review`](.agents/skills/judge-review/SKILL.md) | Rubric scoring, top weaknesses, ranked fixes |
| 14 | 📚 [`documentation`](.agents/skills/documentation/SKILL.md) | README, architecture/API docs that match reality |
| 15 | 🧰 [`resource-discovery`](.agents/skills/resource-discovery/SKILL.md) | Pick the smallest stack from the 153-tool Resource Hub |

---

## 📋 Copy-paste stage prompts

Don't need the full factory run? Grab one phase at a time:

| Goal | Prompt |
|---|---|
| 🏭 Build the full project | [`MASTER_PROMPT.md`](MASTER_PROMPT.md) |
| 🧭 Plan before coding | [`prompts/01_PROJECT_PLANNER.md`](prompts/01_PROJECT_PLANNER.md) |
| 🎨 Frontend only | [`prompts/02_FRONTEND_ENGINEERING.md`](prompts/02_FRONTEND_ENGINEERING.md) |
| ⚙️ Backend + database | [`prompts/03_BACKEND_ENGINEERING.md`](prompts/03_BACKEND_ENGINEERING.md) |
| 🤖 Add an AI/ML feature | [`prompts/04_AI_ML_INTEGRATION.md`](prompts/04_AI_ML_INTEGRATION.md) |
| 🔗 Integrate + test everything | [`prompts/05_INTEGRATION_AND_QA.md`](prompts/05_INTEGRATION_AND_QA.md) |
| 📊 Generate PPTX + pitch package | [`prompts/06_PRESENTATION_AND_PITCH.md`](prompts/06_PRESENTATION_AND_PITCH.md) |
| 🚀 Deploy it | [`prompts/07_DEPLOYMENT.md`](prompts/07_DEPLOYMENT.md) |
| 🏆 Review like a judge | [`prompts/08_JUDGE_REVIEW.md`](prompts/08_JUDGE_REVIEW.md) |
| 🧰 Choose tools / stack | [`prompts/09_RESOURCE_SELECTION.md`](prompts/09_RESOURCE_SELECTION.md) |

Plus ready-to-fill [templates](templates/): project brief, acceptance criteria, API contract,
demo script, presentation outline, README, architecture, and decision log.

---

---

## 🧰 Resource Hub

**First hackathon? Start here.** 153 curated tools in 13 categories — AI APIs, frontend, backend,
databases, deployment, testing, datasets, slides, and learning — each with what it is best for,
its official link, and whether it is local, self-hosted, or hosted.

You do **not** need 153 tools. You need about five. The hub gets you there three ways:

| If you are… | Go to |
|---|---|
| 🆕 A beginner who does not know tool names yet | [Resource Hub — "I need to…" table](resources/RESOURCE_HUB.md) |
| 🍳 Copying a whole proven stack | [Starter stacks](resources/RESOURCE_HUB.md#-starter-stacks-copy-one) |
| 🤖 Letting the AI agent choose | [`prompts/09_RESOURCE_SELECTION.md`](prompts/09_RESOURCE_SELECTION.md) |

> ⚠️ Free tiers, quotas, and licenses change. The hub links official docs for every tool —
> verify current limits there before committing, and record your pick in `docs/DECISIONS.md`.

## 🛡️ Operating rules

These are baked into [`AGENTS.md`](AGENTS.md) and every skill:

1. **The brief is the source of truth.** No silently invented features, users, or metrics.
2. **Working vertical slice first.** A small working product beats a large unfinished scaffold.
3. **Real integration, not fake buttons.** Every primary action works or is labelled planned.
4. **Never expose secrets.** `.env.example` with placeholders; real keys never enter git.
5. **Never fabricate proof.** No invented URLs, accuracy, traction, or test results.
6. **Ask before irreversible actions.** No pushing, deploying, deleting, or paid resources without approval.
7. **Humans stay in control.** Trade-offs are presented; architecture and scope get approved.

---

## 🗂️ Repository map

```text
.
├── README.md                  # you are here
├── MASTER_PROMPT.md           # end-to-end builder prompt
├── AGENTS.md                  # shared instructions for every agent
├── CLAUDE.md                  # Claude Code entry point
├── ide-prompts/               # copy-paste starters: Antigravity · Cursor · Claude Code
├── prompts/                   # 8 stage prompts + tool-selection prompt
├── resources/                 # Resource Hub: 153 tools + starter stacks
├── .agents/skills/            # 15 canonical skills (Antigravity reads these)
├── .agents/rules/             # Antigravity workspace rules
├── .cursor/rules/ + skills/   # Cursor rules + synced skills
├── .claude/skills/            # synced Claude Code skills
├── templates/                 # brief, API contract, demo, deck, README, …
├── examples/                  # a filled-in example brief
├── scripts/                   # helper tools: sync skills + check the repo (explained below)
└── tests/                     # tests that prove the scripts work
```


### 🆕 New here? What each folder means, in plain English

You only need to touch **three** things: `templates/PROJECT_BRIEF.md` (copy it, fill it),
one starter prompt from `ide-prompts/`, and your AI tool. Everything else works in the background.

| Folder / file | What it is | Do you need to touch it? |
|---|---|---|
| `templates/` | Ready-made forms: project brief, API contract, demo script, deck outline | ✅ Yes — copy `PROJECT_BRIEF.md` and fill it in |
| `ide-prompts/` | Copy-paste starter prompts for Antigravity, Cursor, Claude Code | ✅ Yes — paste one into your AI tool |
| `prompts/` | Copy-paste prompts for one phase at a time (plan, frontend, deploy…) | Optional — only if you want one phase |
| `resources/` | [Resource Hub](resources/RESOURCE_HUB.md): 153 tools + starter stacks | Optional — when choosing tools |
| `examples/` | A filled-in example brief, so you can see what "good" looks like | Optional — read it first if stuck |
| `MASTER_PROMPT.md` | The full end-to-end builder prompt | No — your AI tool reads it |
| `AGENTS.md` / `CLAUDE.md` | Shared rules every AI agent here must follow | No — your AI tool reads them |
| `.agents/skills/` | The 15 skills (specialist workflows) — the original copies | No — the agent loads them per phase |
| `.cursor/` / `.claude/` | The same skills, copied where Cursor / Claude Code look for them | No — `scripts/` keeps them in sync |
| `scripts/` | Two small helper programs (explained next) | Rarely — one command after cloning |
| `tests/` | Automated tests proving the scripts work | No — CI runs them on every push |

### ⚙️ Why is there a `scripts/` folder?

Two tiny Python programs live there. Think of them as the factory's backstage staff:
you rarely see them, but they keep everything consistent.

**1. `sync_skills.py` — the photocopy machine 📄**

The 15 skills are written once, in `.agents/skills/`. But Cursor looks for skills in
`.cursor/skills/` and Claude Code in `.claude/skills/`. This script copies every skill
to all three places in one command, so all tools always use the same version:

```bash
python scripts/sync_skills.py     # Windows: py .\scripts\sync_skills.py
```

Run it once after cloning, and again whenever a skill changes. Without it, you would
copy 15 files into 3 folders by hand — and one forgotten copy means one tool silently
uses an outdated skill.

**2. `validate_factory.py` — the quality checker ✅**

This script checks that the repository is complete and consistent: required files exist,
all 15 skills are present, and the Cursor/Claude copies match the originals.
GitHub Actions runs it (plus the tests in `tests/`) on every push — that is what the
green **Validate factory** badge at the top of this README means.

```bash
python scripts/validate_factory.py
```

If it prints `Validation passed`, the factory is intact. If a file was deleted or a
skill copy is stale, it lists exactly what is wrong instead of failing silently later.

---

## ❓ FAQ

<details>
<summary><b>Do I need all 15 skills at once?</b></summary>

No. The agent loads the skill matching the current phase — planning, frontend, backend, testing, slides.
You just paste one starter prompt and approve the plan.
</details>

<details>
<summary><b>Which AI tool should I use?</b></summary>

Whichever your team already has — Google Antigravity, Cursor, or Claude Code.
The skills and standards are identical across all three.
</details>

<details>
<summary><b>Does it generate my PowerPoint too?</b></summary>

Yes — the presentation prompt/skill generates an editable `.pptx` (plus PDF when tooling allows),
speaker notes, a 3-minute pitch script, and judge Q&A, built from your real implementation
and screenshots — never invented numbers.
</details>

<details>
<summary><b>Is the project it builds mine?</b></summary>

Yes. This toolkit is MIT-licensed; projects you build with it are yours.
Guidance on choosing your project's licence: [templates/LICENSE_DECISION.md](templates/LICENSE_DECISION.md).
Always check your hackathon's own rules on AI-generated code and IP.
</details>

<details>
<summary><b>A skill or rule isn't being detected. Now what?</b></summary>

Re-run `python scripts/sync_skills.py`, then check the official docs — tool file discovery
changes between releases:
[Antigravity skills](https://antigravity.google/docs/skills/) ·
[Cursor best practices](https://cursor.com/blog/agent-best-practices) ·
[Claude Code skills](https://code.claude.com/docs/en/skills)
</details>

---

<details>
<summary><b>Which tools should my team use?</b></summary>

Start from a [starter stack](resources/RESOURCE_HUB.md#-starter-stacks-copy-one), then check alternatives in the
[Resource Hub](resources/RESOURCE_HUB.md). Or paste
[`prompts/09_RESOURCE_SELECTION.md`](prompts/09_RESOURCE_SELECTION.md) and let the agent recommend
the smallest stack from the catalog — with fallbacks, not hype.
</details>

## 🤝 Contributing

New skill, sharper prompt, better template? PRs are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Edit canonical skills in `.agents/skills/`, run the sync + validate scripts, and open a PR.

If this factory helped your team ship, a ⭐ helps other students find it.

---

## 👨‍💻 Author

Built by **[Navin Karavade](https://github.com/navin-oss)** — AI/ML & backend-focused engineer
who got tired of 3 AM slide decks and dead demo buttons.

## 📄 License

[MIT](LICENSE) © 2026 Navin Karavade — use it, fork it, win with it. 🏆
