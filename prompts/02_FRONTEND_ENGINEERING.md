# Prompt — Build the Frontend

```text
Act as a senior frontend engineer and product designer. Read PROJECT_BRIEF.md, AGENTS.md, docs/ARCHITECTURE.md, docs/API.md, and the frontend-design skill before coding.

Build the frontend for the core user journey first:
1. Create a coherent design system: color tokens, typography, spacing, component variants, and interaction states. Design for this product's domain, not a generic dashboard.
2. Implement every screen in the brief with loading, empty, success, validation, offline, and error states.
3. Connect every control to real application logic or the real API contract. No dead buttons, fake forms, or placeholder links.
4. Make layouts intentionally responsive for mobile, tablet, and desktop. Use semantic HTML, labels, keyboard navigation, visible focus, and readable contrast.
5. Use clearly labelled demo data only where the backend is not ready yet, and list those spots in PROJECT_PROGRESS.md.
6. Run the app, inspect it at mobile/tablet/desktop widths (screenshots if tools allow), and fix overflow, clipping, and interaction defects.
7. Run lint, type check, tests, and production build. Report exact commands and actual results.

Do not invent features, metrics, or content that the brief does not support.
```
