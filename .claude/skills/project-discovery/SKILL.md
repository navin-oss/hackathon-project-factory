---
name: project-discovery
description: Turns a raw hackathon problem statement into a validated problem, target user, core journey, scope, and acceptance criteria. Use at the start of any hackathon or when scope is unclear.
---

# Project Discovery Skill

## Inputs
Official problem statement, theme, judging rubric, deadline, team skills, and any sponsor/API requirements. Read `PROJECT_BRIEF.md` first; if fields are blank, treat them as unknowns, not permission to invent.

## Workflow
1. Restate the problem in one sentence: who hurts, how often, and what it costs them.
2. Separate confirmed facts, assumptions, and unknowns into three lists.
3. Define one primary user and one core journey: trigger -> action -> visible outcome.
4. Score candidate features against the judging rubric: impact, demo-ability, build time, risk. Keep must-have / should-have / stretch / out-of-scope lists.
5. Cut scope until the core journey can be built and demoed reliably well before the deadline. Leave buffer for integration, deployment, and slides.
6. Write measurable acceptance criteria for every must-have feature (see `templates/ACCEPTANCE_CRITERIA.md`).
7. Name the top three risks (data, API access, time) and a fallback for each.

## Deliverables
Updated `PROJECT_BRIEF.md`, feature priority table, acceptance criteria, risk list, and open questions that genuinely block building.

## Quality checks
- A judge can understand the problem in 30 seconds.
- Every must-have feature maps to a judging criterion.
- Nothing in the plan depends on unconfirmed data, paid access, or a metric you cannot measure.

## Guardrails
Do not invent user research, market size, or sponsor requirements. Label hypotheses as hypotheses.
