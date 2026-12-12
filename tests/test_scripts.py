#!/usr/bin/env python3
"""Tests for scripts/sync_skills.py and scripts/validate_factory.py.

Run from the repository root:
    python -m unittest discover -s tests -v
"""
import json
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run_script(name: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / name)],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )


class TestValidateFactory(unittest.TestCase):
    def test_repository_is_valid(self):
        result = run_script("validate_factory.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Validation passed", result.stdout)


class TestSyncSkills(unittest.TestCase):
    def test_sync_is_idempotent_and_valid(self):
        result = run_script("sync_skills.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        # After syncing, the validator must still pass.
        check = run_script("validate_factory.py")
        self.assertEqual(check.returncode, 0, check.stdout + check.stderr)

    def test_sync_prunes_stale_skills(self):
        stale = ROOT / ".cursor" / "skills" / "__stale_test_skill__"
        stale.mkdir(parents=True, exist_ok=True)
        (stale / "SKILL.md").write_text("stale\n", encoding="utf-8")
        try:
            result = run_script("sync_skills.py")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertFalse(stale.exists(), "stale skill copy was not pruned")
        finally:
            if stale.exists():
                (stale / "SKILL.md").unlink(missing_ok=True)
                stale.rmdir()

    def test_synced_copies_match_canonical(self):
        canonical = ROOT / ".agents" / "skills"
        for skill in sorted(p for p in canonical.iterdir() if p.is_dir()):
            expected = (skill / "SKILL.md").read_text(encoding="utf-8")
            for mirror in (".cursor", ".claude"):
                copy = ROOT / mirror / "skills" / skill.name / "SKILL.md"
                self.assertTrue(copy.is_file(), f"missing {copy}")
                self.assertEqual(copy.read_text(encoding="utf-8"), expected)


class TestResourceCatalog(unittest.TestCase):
    def test_catalog_matches_hub_and_portal(self):
        catalog = json.loads((ROOT / "resources" / "TOOLS_CATALOG.json").read_text(encoding="utf-8"))
        tools = catalog["tools"]
        self.assertEqual(catalog["tool_count"], len(tools))
        self.assertGreaterEqual(len(tools), 150)
        self.assertEqual(len({t["name"].lower() for t in tools}), len(tools), "duplicate tool names")
        hub = (ROOT / "docs" / "RESOURCE_HUB.md").read_text(encoding="utf-8")
        portal = (ROOT / "resources" / "index.html").read_text(encoding="utf-8")
        for tool in tools:
            self.assertIn(tool["name"], hub)
            self.assertIn(tool["url"], hub)
            self.assertIn(tool["name"], portal)
        for rel in ("resources/STACK_RECIPES.md", "prompts/09_RESOURCE_SELECTION.md",
                    ".agents/skills/resource-discovery/SKILL.md"):
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")


if __name__ == "__main__":
    unittest.main()
