---
name: system-architecture
description: Designs a lean, buildable system architecture: components, data flow, API contracts, stack choice, and decision records. Use before coding or when frontend/backend/AI parts must fit together.
---

# System Architecture Skill

## Inputs
Completed brief, acceptance criteria, team stack skills, deadline, deployment and budget constraints.

## Workflow
1. Draw the system context: users, frontend, backend, database, external APIs/AI services, and trust boundaries.
2. Prefer a modular monolith. Justify any extra service by independent scaling, deployment, or a hard technical boundary.
3. Choose the stack from team skill + deadline + hosting cost, not fashion. Record alternatives considered in `docs/DECISIONS.md`.
4. Define entities, relationships, and the API contract (see `templates/API_CONTRACT.md`) before parallel frontend/backend work.
5. Specify authn/authz, validation, error format, logging, timeouts, and rate limits.
6. Plan the thinnest end-to-end vertical slice and the order of milestones.
7. Include a Mermaid architecture diagram that matches the real components.

## Deliverables
`docs/ARCHITECTURE.md`, `docs/API.md` (if APIs exist), `docs/DECISIONS.md`, milestone checklist in `PROJECT_PROGRESS.md`.

## Quality checks
- Every box in the diagram exists in code or is marked planned.
- Frontend and backend types/contracts agree.
- The design can be deployed on the stated budget.

## Guardrails
No microservices, queues, or Kubernetes by default. Complexity must earn its place in a hackathon.
