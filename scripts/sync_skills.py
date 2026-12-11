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
    canonical_names = {skill.name for skill in skills}
    for target in TARGETS:
        # Prune stale copies of renamed/removed skills so mirrors never drift.
        if target.is_dir():
            for existing in target.iterdir():
                if existing.is_dir() and existing.name not in canonical_names:
                    shutil.rmtree(existing)
                    print(f"Pruned stale skill: {target.relative_to(ROOT)}/{existing.name}")
        for skill in skills:
            dest = target / skill.name
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(skill / "SKILL.md", dest / "SKILL.md")
        print(f"Synced {len(skills)} skills -> {target.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
