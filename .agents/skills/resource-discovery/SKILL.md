---
name: resource-discovery
description: Chooses the smallest suitable stack from the curated Resource Hub catalog instead of guessing tools from memory. Use before architecture or whenever an external API, database, AI provider, automation tool, dataset, or deployment platform must be selected.
---

# Resource Discovery Skill

## Inputs
Completed brief, team skills, deadline, budget, deployment constraints, data-privacy limits.

## Workflow
1. Read `docs/RESOURCE_HUB.md`, `resources/TOOLS_CATALOG.json`, and `resources/STACK_RECIPES.md` before proposing any external service.
2. Start from the closest starter stack recipe. Deviate only with a stated reason.
3. Map each requirement to the smallest suitable set of tools: one frontend, one backend, one primary database, one model provider, one deployment path, unless a real requirement justifies more.
4. For important choices give one default pick plus at most 2–3 viable alternatives, with trade-offs.
5. Verify official docs and current pricing/limits on the day of implementation. Never invent quotas, model names, or features; link the official page from the catalog.
6. Check license and acceptable-use terms, especially for self-hosting, commercial use, datasets, images, fonts, and models.
7. Record selected tools, why, required accounts, environment variables, and the fallback plan in `docs/DECISIONS.md`.

## Deliverables
Stack table (layer -> pick -> why -> fallback) and an updated `docs/DECISIONS.md`.

## Quality checks
- Every recommended tool exists in the catalog with an official link.
- No tool is added just because it is listed or fashionable.
- Secrets stay in environment variables; no key is committed or pasted into chat.
- A fallback exists for every external service, especially the AI provider.

## Guardrails
Ask before creating accounts, enabling billing, provisioning paid resources, or deploying publicly.
Do not send private user data to an unapproved provider.
