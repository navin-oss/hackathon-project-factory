---
name: ai-ml-integration
description: Integrates AI/ML features responsibly: model choice, prompts, structured outputs, evaluation, cost, latency, and fallbacks. Use whenever a project uses LLMs, ML models, or AI APIs.
---

# AI/ML Integration Skill

## Inputs
Problem and core journey, data availability/licence, provider/model options, budget, latency and privacy constraints.

## Workflow
1. Justify AI: compare a conventional implementation with the AI version. Add AI only where it materially improves the outcome.
2. Choose model/provider by task fit, cost, latency, context limits, and data policy. Verify current API usage in official docs.
3. Define input/output schemas. Validate structured outputs; handle malformed responses, timeouts, and provider outages.
4. Design prompts/preprocessing with examples; version them in the repo like code.
5. Build an evaluation set from realistic cases. Measure quality before claiming any accuracy or speed number.
6. Add a deterministic fallback so the product stays useful when the model is unavailable or unsure.
7. Show users when output is AI-generated, surface uncertainty, and keep a human in the loop for consequential decisions.
8. Track token/API cost per request and set caps, caching, and rate limits.

## Deliverables
Working AI feature with fallback, evaluation notes with real measured results, `.env.example` placeholders, cost/latency notes.

## Quality checks
- Failure of the AI provider does not break the core journey.
- No API keys in code, logs, screenshots, or slides.
- Every metric shown to judges was actually measured on a documented test set.

## Guardrails
Never fabricate accuracy, benchmarks, or dataset size. Never send sensitive user data to a provider without explicit approval.
