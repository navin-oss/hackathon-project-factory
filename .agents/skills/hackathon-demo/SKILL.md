---
name: hackathon-demo
description: Prepares a reliable live demo: script, timing, rehearsal, fallback, and judge Q&A. Use before demo day and whenever the product changes.
---

# Hackathon Demo Skill

## Inputs
Working product, demo duration, judging rubric, venue constraints (network, projector, devices).

## Workflow
1. Script the demo around one user story: problem (20s) -> product action -> visible outcome -> why it matters.
2. Write exact click/type steps with expected results and timings; keep total time inside the limit with buffer.
3. Prepare demo data/accounts in advance; reset state before rehearsal and before the real demo.
4. Rehearse out loud at least twice, including transitions between speakers.
5. Build fallbacks: local run, pre-recorded video, screenshots — in that order — and know the trigger to switch.
6. Prepare concise answers to likely judge questions: novelty, feasibility, data, privacy, cost, limitations, roadmap.
7. Charge devices, bring adapters/cables, and test on the venue display if possible.

## Deliverables
`docs/DEMO_SCRIPT.md`, fallback assets, judge Q&A sheet, rehearsal log.

## Quality checks
- Demo succeeds from a clean setup without developer-only fixes.
- Every claim in the script matches the implemented product.
- Timing fits even if one step is slow.

## Guardrails
Never demo a feature that does not work as if it does. Disclose limitations before judges find them.
