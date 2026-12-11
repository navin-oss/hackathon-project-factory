# Prompt — Generate Hackathon PowerPoint and Pitch Package

```text
Act as a professional presentation designer, technical storyteller, and hackathon pitch coach. Read PROJECT_BRIEF.md, README.md, docs/ARCHITECTURE.md, docs/API.md, PROJECT_PROGRESS.md, and the actual source code. Use the real implemented product as the source of truth.

Create an editable PowerPoint deck at:
- deliverables/presentation/hackathon-pitch.pptx
- deliverables/presentation/source/ (all source code and editable diagrams/assets used to generate the deck)
- deliverables/presentation/speaker-notes.md
- deliverables/presentation/pitch-script-3min.md
- deliverables/presentation/judge-qa.md

Export `hackathon-pitch.pdf` as well if a reliable PDF export tool is available. Use PptxGenJS when the project is JavaScript/TypeScript-first and dependencies are available; otherwise use python-pptx if installed. If neither is available, select a documented editable format/tool that is actually supported in this environment. Do not claim a file exists until it has been generated and checked.

Create a competition-ready story, normally 8–12 slides unless the official rules specify a different limit:
1. Title, one-line value proposition, team/project identity.
2. Problem: who experiences it, what is broken, and why it matters.
3. Current gap / opportunity: why existing approaches are insufficient (cite sources if research was performed).
4. Solution: what the product does and how the user benefits.
5. Product walkthrough: actual screenshots and the critical workflow.
6. Architecture: system diagram and key technical choices.
7. AI/ML or technical innovation: only if real and relevant; explain evaluation and limitations.
8. Impact and validation: verified metrics, test results, or clearly labelled hypotheses—never invented traction.
9. Feasibility, security, privacy, and deployment.
10. Roadmap, limitations, and next steps.
11. Team and responsibilities (only confirmed information).
12. Closing: memorable takeaway and clear ask.

Design requirements:
- Create a distinctive, coherent visual system aligned with the product domain.
- Use a 16:9 widescreen canvas unless event rules specify otherwise.
- Give every slide one main message, a clear headline, and a useful visual.
- Prefer real product screenshots, custom diagrams, concise charts, and visual evidence over paragraphs.
- Maintain consistent typography, spacing, alignment, contrast, and color tokens.
- Keep body copy readable from a projector; avoid tiny footnotes and dense code.
- Use real, licensed, or original assets. Attribute third-party assets and research.
- Do not use fake logos, fake user counts, fabricated charts, placeholder citations, or unsupported claims.
- Do not add animations unless they improve the story and remain robust in PowerPoint.

Generation and QA:
- Keep the deck fully editable; do not render every slide as one flat image.
- Add speaker notes or a separate presenter script with timing and transition cues.
- Render/export every slide to images or PDF when tools permit; inspect every slide for text overflow, clipping, font substitution, broken images, diagram readability, and inconsistent alignment.
- Fix all detected defects and regenerate the final deck.
- Confirm the PPTX opens and report the exact output paths and export limitations.

Also prepare a 3-minute pitch script, a 60-second backup pitch, live demo steps, a demo failure fallback, and concise answers to likely judge questions. Be honest about unfinished features and evaluation limits.
```
