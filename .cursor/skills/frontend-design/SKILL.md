---
name: frontend-design
description: Builds a polished, responsive, accessible frontend with a real design system and working states. Use for UI/UX, screens, components, and frontend integration.
---

# Frontend Design Skill

## Inputs
Brief, core journey, API contract, brand/domain cues, target devices.

## Workflow
1. Define a design system first: color tokens, typography scale, spacing, radius, shadows, component variants, and focus/hover/disabled states.
2. Design for the product domain, not a generic AI dashboard. One primary action per screen.
3. Build screens for the core journey first, then supporting screens.
4. Implement loading, empty, success, validation, offline, and error states for every data view.
5. Wire every visible control to real logic. No dead buttons, fake forms, or placeholder links presented as done.
6. Make it responsive intentionally at mobile, tablet, and desktop widths; test with real content lengths.
7. Accessibility: semantic HTML, labels, keyboard navigation, visible focus, sufficient contrast, alt text.
8. If browser tools exist, run the app and inspect screenshots at each breakpoint; fix overflow and clipping.

## Deliverables
Working frontend, design tokens/components, responsive + accessibility checks recorded in `PROJECT_PROGRESS.md`.

## Quality checks
- Core journey completable on a phone-sized viewport.
- No lorem ipsum, no unlabelled demo data, no broken links.
- Forms validate and show errors next to the field.

## Guardrails
Do not use unlicensed images/fonts. Do not claim a screen works until it was run.
