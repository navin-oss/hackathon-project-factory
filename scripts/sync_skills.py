#!/usr/bin/env python3
"""Mirror canonical skills from .agents/skills/ into Cursor and Claude Code locations.

Antigravity reads .agents/skills/ directly. Cursor uses .cursor/skills/ and
Claude Code uses .claude/skills/, so this script copies each canonical
SKILL.md into both. Run after cloning or editing any canonical skill:

    python scripts/sync_skills.py
"""
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CANONICAL = ROOT / ".agents" / "skills"
TARGETS = [ROOT / ".cursor" / "skills", ROOT / ".claude" / "skills"]


def main() -> int:
    if not CANONICAL.is_dir():
        print(f"Canonical skills directory not found: {CANONICAL}")
        return 1
    skills = sorted(p for p in CANONICAL.iterdir() if (p / "SKILL.md").is_file())
    if not skills:
        print("No canonical skills found.")
        return 1
    for target in TARGETS:
        for skill in skills:
            dest = target / skill.name
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(skill / "SKILL.md", dest / "SKILL.md")
        print(f"Synced {len(skills)} skills -> {target.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
