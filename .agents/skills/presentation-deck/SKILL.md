---
name: presentation-deck
description: Produces an editable hackathon PowerPoint pitch deck, speaker notes, visual diagrams, and PDF export using verified product facts and inspected slides. Use when preparing a demo day or project presentation.
---
# Presentation Deck Skill

## Inputs
Read the official brief/rubric, README, actual implementation, architecture, test results, real screenshots, and any verified research sources.

## Story
Use problem → gap → solution → product demo → architecture → differentiator → validation/impact → feasibility/trust → roadmap → team → ask. Follow official slide/time limits; otherwise use 8–12 widescreen slides.

## Build
1. Define one message per slide and a clear narrative arc.
2. Select a consistent visual identity, typography, palette, grid, and spacing system.
3. Prefer actual screenshots, simple diagrams, and charts with labelled units and sources.
4. Keep the PPTX editable. Use PptxGenJS for a JS/TS workflow or python-pptx for Python when available.
5. Keep source code/assets next to the final deck.
6. Create speaker notes or a separate presenter script and judge Q&A.
7. Export PDF when supported.

## QA
- Render all slides to images/PDF where possible and inspect every slide.
- Fix overflow, clipping, tiny text, broken media, font substitution, and alignment defects.
- Verify charts, data labels, citations, and claims against source files.

## Guardrails
Do not invent traction, user counts, accuracy, performance, partnerships, sponsor endorsements, team roles, or deployment status. Mark assumptions and hypotheses clearly. Do not use unlicensed images or unsupported citations.
