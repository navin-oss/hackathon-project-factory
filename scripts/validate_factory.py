#!/usr/bin/env python3
"""Validate the Hackathon Project Factory structure.

Checks required files, the 15 canonical skills (frontmatter name matches the
folder), synced Cursor/Claude copies, stage prompts, IDE prompts, and
templates. Exits non-zero and lists every problem it finds.

    python scripts/validate_factory.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

SKILLS = [
    "project-discovery", "system-architecture", "frontend-design",
    "backend-engineering", "database-design", "ai-ml-integration",
    "github-workflow", "qa-testing", "security-review", "deployment",
    "presentation-deck", "hackathon-demo", "judge-review", "documentation", "resource-discovery",
]
REQUIRED = [
    "README.md", "MASTER_PROMPT.md", "AGENTS.md", "CLAUDE.md", "LICENSE",
    "templates/PROJECT_PROGRESS.md", "CONTRIBUTING.md", "SECURITY.md",
    "ide-prompts/ANTIGRAVITY.md", "ide-prompts/CURSOR.md",
    "ide-prompts/CLAUDE_CODE.md",
    "prompts/01_PROJECT_PLANNER.md", "prompts/02_FRONTEND_ENGINEERING.md",
    "prompts/03_BACKEND_ENGINEERING.md", "prompts/04_AI_ML_INTEGRATION.md",
    "prompts/05_INTEGRATION_AND_QA.md", "prompts/06_PRESENTATION_AND_PITCH.md",
    "prompts/07_DEPLOYMENT.md", "prompts/08_JUDGE_REVIEW.md",
    "templates/PROJECT_BRIEF.md", "templates/ACCEPTANCE_CRITERIA.md",
    "templates/API_CONTRACT.md", "templates/DEMO_SCRIPT.md",
    "templates/PRESENTATION_OUTLINE.md",
    "scripts/sync_skills.py", "scripts/validate_factory.py",
    "docs/RESOURCE_HUB.md", "resources/index.html",
    "resources/STACK_RECIPES.md", "resources/TOOLS_CATALOG.json",
    "prompts/09_RESOURCE_SELECTION.md",
]


def main() -> int:
    problems = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            problems.append(f"missing required file: {rel}")
    for name in SKILLS:
        canonical = ROOT / ".agents" / "skills" / name / "SKILL.md"
        if not canonical.is_file():
            problems.append(f"missing canonical skill: {name}")
            continue
        text = canonical.read_text(encoding="utf-8")
        if f"name: {name}" not in text:
            problems.append(f"skill frontmatter name mismatch: {name}")
        if "description:" not in text:
            problems.append(f"skill missing description: {name}")
        for mirror in (".cursor", ".claude"):
            copy = ROOT / mirror / "skills" / name / "SKILL.md"
            if not copy.is_file():
                problems.append(f"missing synced skill: {mirror}/skills/{name} (run scripts/sync_skills.py)")
            elif copy.read_text(encoding="utf-8") != text:
                problems.append(f"synced skill out of date: {mirror}/skills/{name} (run scripts/sync_skills.py)")
    if problems:
        print("Validation FAILED:")
        for p in problems:
            print(f"  - {p}")
        return 1
    total = sum(1 for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts)
    print(f"Validation passed: {len(SKILLS)} canonical skills, 3 IDE integrations, {total} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
