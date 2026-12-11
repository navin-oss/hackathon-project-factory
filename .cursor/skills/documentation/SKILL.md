---
name: documentation
description: Writes README, architecture/API docs, setup guides, and contribution docs that match the real project. Use when documenting or before publishing a repo.
---

# Documentation Skill

## Inputs
Actual code, commands that were run, architecture, deployment status, screenshots.

## Workflow
1. README first screen: project name, one-line value proposition, screenshot/demo link, problem, solution, key features.
2. Setup that a stranger can follow: prerequisites, clone, env vars, install, run, test — with exact commands verified on a clean checkout.
3. Document architecture (diagram + components), API (endpoints, schemas, errors), and decisions with trade-offs.
4. State limitations, demo-data labels, privacy behaviour, and roadmap honestly.
5. Add contribution guidance, issue/PR templates, and a licence chosen by the owner.
6. Keep docs in sync: any behaviour change updates docs in the same commit/PR.

## Deliverables
`README.md`, `docs/ARCHITECTURE.md`, `docs/API.md` (if applicable), setup/test/deploy instructions.

## Quality checks
- Every command in the README was executed successfully as written.
- No placeholder text, dead links, or badges for services not actually configured.
- A new teammate can run the project without asking the author.

## Guardrails
Never document features, metrics, or deployment status that do not exist.
