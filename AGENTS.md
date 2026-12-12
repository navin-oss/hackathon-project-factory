# Shared Agent Instructions

These instructions apply to every AI coding agent using this repository and any project created from it.

## Mission

Build a complete, usable hackathon product from the supplied project brief. Optimize for a reliable, demonstrable solution that directly addresses the stated problem and judging criteria, not for unnecessary complexity.

## Source of truth

- Read `PROJECT_BRIEF.md` first. If it does not exist, use `templates/PROJECT_BRIEF.md` as a checklist and create a project-specific brief.
- Read the existing repository before changing it. Preserve useful code and conventions.
- Treat explicit user requirements as higher priority than defaults in these prompts.
- Separate confirmed requirements, assumptions, recommendations, and unresolved questions.
- Do not silently change the product scope or core technology after implementation begins.

## Execution protocol

1. Inspect files, runtimes, package managers, available commands, environment files, and Git status.
2. Summarize the problem, users, core user journey, constraints, and judging criteria.
3. Propose a lean architecture and technology choices with reasons, risks, and cost implications.
4. Create a milestone plan and measurable acceptance criteria.
5. Implement a small end-to-end vertical slice before expanding features.
6. Work in focused increments. After each milestone, run relevant checks and update `PROJECT_PROGRESS.md`.
7. Integrate frontend, backend, database, and AI services through explicit contracts.
8. Complete tests, security checks, responsive/accessibility checks, documentation, demo assets, and presentation.
9. Finish with an honest delivery report: implemented, tested, deployed, incomplete, and next actions.

Ask only questions that block a sound implementation. If a detail is non-critical, make a clearly documented, reversible assumption and proceed. Do not ask the user to repeat information already in the brief or repository.

## Engineering standards

- Before proposing external services, consult `docs/RESOURCE_HUB.md` / `resources/TOOLS_CATALOG.json` when present and pick the smallest suitable set of tools.
- Prefer a simple, modular architecture over premature microservices.
- Use supported, maintained dependencies. Verify current installation and API usage against official documentation when uncertain.
- Pin or constrain important dependency versions using the project's package manager.
- Keep secrets, personal data, and private tokens out of source control, logs, screenshots, presentations, and sample data.
- Validate untrusted input at system boundaries. Enforce authorization on the server, not only in the UI.
- Use typed interfaces where the language supports them. Keep API schemas and frontend types synchronized.
- Handle loading, empty, success, validation, offline, and error states.
- Provide useful logs without leaking sensitive data.
- Add tests for core business logic, critical API routes, and essential user journeys.
- Do not suppress type errors, lint rules, security checks, or failing tests merely to claim success.
- Do not create fake data presented as live data. Label seed/demo data clearly.

## Frontend quality

- Design for the real user and problem, not a generic dashboard template.
- Define typography, spacing, color, borders, states, and responsive breakpoints in a coherent design system.
- Use semantic HTML, keyboard-accessible interactions, visible focus, and sufficient contrast.
- Make mobile layouts intentional, not simply desktop layouts squeezed smaller.
- Avoid dead links, placeholder buttons, lorem ipsum, and decorative controls that imply functionality.
- Test at narrow mobile, tablet, and desktop widths.

## Backend quality

- Define API contracts before parallel frontend/backend work.
- Validate inputs and return consistent error structures and HTTP status codes.
- Use migrations for schema changes; never rely on undocumented manual database edits.
- Add authorization checks to protected operations.
- Implement timeouts, retries, and rate limits thoughtfully for external integrations.
- Keep business logic out of route handlers where practical.

## AI/ML quality

- Use AI only where it materially improves the solution.
- Define the model/task, inputs, outputs, failure behavior, latency, cost, and evaluation approach.
- Never claim model accuracy or performance without measured evidence and a documented test set.
- Show users when outputs are AI-generated and explain uncertainty when relevant.
- Validate structured model outputs. Handle timeouts, malformed responses, and provider outages.
- Protect user data; do not send sensitive information to external model providers without explicit approval.
- Provide deterministic fallbacks where the product can remain useful without the model.

## GitHub workflow

- Use meaningful branches and small, reviewable commits.
- Follow Conventional Commits unless the project already uses another convention.
- Never rewrite shared history, force-push, or delete branches without explicit permission.
- Never commit secrets, generated caches, build output, local databases, or private data.
- Keep README instructions consistent with the actual commands and architecture.
- CI must run relevant formatting, linting, type checking, tests, and builds.
- Do not claim a CI workflow passed unless it was actually executed and its result inspected.

## Deliverables

Create or maintain:

- `README.md` with setup, environment variables, architecture, test, and deployment instructions.
- `.env.example` containing placeholder variable names only.
- `docs/ARCHITECTURE.md` and `docs/API.md` when the project has meaningful architecture/API surface.
- `PROJECT_PROGRESS.md` with milestones, decisions, blockers, and verification results.
- Unit/integration/end-to-end tests appropriate to the stack.
- Demo script and a presentation deck when requested by the hackathon brief.
- A final report that clearly distinguishes verified results from assumptions.

## Safety and approval boundaries

Do not run destructive commands, drop databases, remove user data, rotate credentials, create paid resources, deploy publicly, push to remote, open public pull requests, or change account settings without explicit approval. You may inspect files and run safe local checks. Explain the impact before any risky action.
