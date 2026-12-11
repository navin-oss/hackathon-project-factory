---
name: deployment
description: Prepares and verifies deployment: hosting choice, environment variables, build, health checks, and rollback. Use when putting a hackathon project online.
---

# Deployment Skill

## Inputs
Stack, budget, expected traffic, database/AI dependencies, deadline.

## Workflow
1. Pick hosting that fits the stack and budget; verify current free-tier limits and terms in official docs.
2. Document every environment variable in `.env.example` (placeholders) and the real values only in the provider's secret store.
3. Define build command, start command, migrations, seed/reset steps, and health-check endpoint.
4. Deploy to a preview/staging URL first when available; test the core journey there.
5. After approved production deployment, verify the live URL, health endpoint, core journey, and logs from a clean browser session.
6. Write rollback steps and a demo-day fallback (local run, screenshots, or recording) in case the venue network fails.

## Deliverables
Deployment config, documented env vars, verified live URL (only if actually deployed), rollback + fallback plan.

## Quality checks
- The live URL works for someone who is not logged into your accounts.
- No secrets in build logs or client-side bundles.
- Cold-start behaviour is known and acceptable for the demo.

## Guardrails
Never create paid resources or deploy publicly without explicit approval. Never fabricate a live URL.
