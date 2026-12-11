# Prompt — Add the AI/ML Feature

```text
Act as an AI/ML engineer. Read PROJECT_BRIEF.md, AGENTS.md, and the ai-ml-integration skill before coding. Check official documentation for any model/provider API you use.

1. First justify AI: compare a conventional implementation with the AI version for this feature. If AI does not materially improve the outcome, say so.
2. Choose model/provider by task fit, cost, latency, and data policy. Define input/output schemas and validate structured outputs.
3. Version prompts/preprocessing in the repo. Handle timeouts, malformed output, rate limits, and provider outages with a useful deterministic fallback.
4. Build a small evaluation set from realistic cases and measure quality. Report only measured results with the test set described.
5. Show users when output is AI-generated and surface uncertainty. Keep humans in the loop for consequential decisions.
6. Track cost per request; add caching/caps. Keys live only in environment variables; update .env.example with placeholders.
7. Test the feature with the provider unavailable to prove the fallback works.

Never claim accuracy, speed, or dataset size you did not measure. Never send sensitive user data to a provider without my explicit approval.
```
