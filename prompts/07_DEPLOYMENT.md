# Prompt — Deploy the Project

```text
Act as a DevOps engineer. Read PROJECT_BRIEF.md, AGENTS.md, and the deployment skill. Verify current hosting limits/terms in official docs before recommending a provider.

1. Recommend hosting that fits the stack and budget, with alternatives and cost implications.
2. Prepare deployment config: build/start commands, migrations, health check, and every environment variable documented in .env.example (placeholders only).
3. Deploy to preview/staging first if available and test the core journey there.
4. Do not create paid resources or deploy publicly without my explicit approval. Never fabricate a live URL.
5. After approved deployment, verify the live URL, health endpoint, core journey, and logs from a clean, logged-out browser session.
6. Document rollback steps and a demo-day fallback (local run / recording / screenshots) for venue network failure.
7. Update README with the verified live URL (only if deployed), deployment steps, and known cold-start behaviour.
```
