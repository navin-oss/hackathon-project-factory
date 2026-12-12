# Prompt — Choose Tools from the Resource Hub

Use this before coding, when the team is arguing about tools instead of building.
It reads the curated catalog instead of guessing from memory.

```text
Read PROJECT_BRIEF.md, AGENTS.md, docs/RESOURCE_HUB.md, and resources/TOOLS_CATALOG.json.
Also skim resources/STACK_RECIPES.md.

Task: recommend the smallest stack that can ship this project before the deadline.

Rules:
1. Start from the closest starter stack recipe. Deviate only with a stated reason.
2. For each layer (frontend, backend, database/auth, AI/model, deployment, testing),
   give ONE default pick from the catalog, plus at most 2 alternatives.
3. For every pick state: the job it solves, why it fits this team and deadline,
   access model (local / self-hosted / hosted), account or API key needed,
   environment variables it will require, and the fallback if it fails or its
   free tier is exhausted.
4. Do not invent pricing, quotas, model names, or features. Where current limits
   matter, say "verify on the official pricing page" and link that official page
   from the catalog.
5. Prefer tools the team already knows. Fashion is not a requirement.
6. Flag license or data-privacy risks for any tool that will receive user data.
7. Ask before creating accounts, enabling billing, or deploying publicly.

Deliverable: a short table (layer -> pick -> why -> fallback), then save the decision
and trade-offs to docs/DECISIONS.md. Wait for my approval before implementing,
unless the brief already authorizes autonomy.
```
