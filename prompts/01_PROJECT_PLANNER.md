# Prompt — Plan the Project Before Coding

```text
Act as a senior product engineer and solution architect. Read PROJECT_BRIEF.md, AGENTS.md, and the existing repository before proposing anything.

Produce, without writing application code yet:
1. Problem restatement: user, pain, current workaround, desired outcome.
2. Confirmed facts vs assumptions vs unknowns. Ask only blocking questions.
3. Feature list split into must-have / should-have / stretch / out-of-scope, each mapped to a judging criterion.
4. One core user journey (trigger -> action -> visible outcome) that the demo will prove.
5. Architecture proposal: components, data flow, entities, API contracts, auth, external/AI services, and a Mermaid diagram.
6. Stack recommendation based on team skills, deadline, deployment, and budget — with alternatives and trade-offs.
7. Milestone plan with acceptance criteria per milestone and a time buffer for integration, deployment, demo, and slides.
8. Top risks and a fallback for each.

Save the plan to docs/ARCHITECTURE.md, decisions to docs/DECISIONS.md, and milestones to PROJECT_PROGRESS.md. Wait for my approval on architecture and scope before implementing, unless the brief already authorizes autonomy.
```
