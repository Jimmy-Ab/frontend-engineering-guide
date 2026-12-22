#!/usr/bin/env python3
"""Tests for the repository scripts. Run: python3 -m unittest discover -s scripts"""
from pathlib import Path
import contextlib
import io
import tempfile
import unittest

import check_links
from validate_skills import validate_skill

VALID = """---
name: demo-skill
description: Does a thing. Use when testing.
license: MIT
metadata:
  version: "1.0"
---

# Demo

See [checklist](references/quality-checklist.md).
"""


class ValidateSkillTest(unittest.TestCase):
    def make(self, skill_md, folder="demo-skill", refs=("quality-checklist.md",)):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        skill = root / folder
        (skill / "references").mkdir(parents=True)
        (skill / "SKILL.md").write_text(skill_md, encoding="utf-8")
        for ref in refs:
            (skill / "references" / ref).write_text("# Ref\n", encoding="utf-8")
        return skill

    def test_valid_skill_passes(self):
        self.assertEqual(validate_skill(self.make(VALID)), [])

    def test_name_must_match_directory(self):
        self.assertIn("does not match directory", " ".join(validate_skill(self.make(VALID, folder="other"))))

    def test_invalid_name_characters(self):
        errors = validate_skill(self.make(VALID.replace("name: demo-skill", "name: Demo--Skill")))
        self.assertIn("lowercase", " ".join(errors))

    def test_description_too_long(self):
        errors = validate_skill(self.make(VALID.replace("Does a thing. Use when testing.", "x" * 1025)))
        self.assertIn("exceeds 1024", " ".join(errors))

    def test_unknown_key(self):
        errors = validate_skill(self.make(VALID.replace("license: MIT", "license: MIT\nversion: 1")))
        self.assertIn("unknown frontmatter key 'version'", " ".join(errors))

    def test_link_escaping_skill_directory(self):
        errors = validate_skill(self.make(VALID + "\n[doc](../../docs/x.md)\n"))
        self.assertIn("escapes the skill directory", " ".join(errors))

    def test_broken_link(self):
        errors = validate_skill(self.make(VALID + "\n[missing](references/missing.md)\n"))
        self.assertIn("broken link", " ".join(errors))

    def test_orphan_reference(self):
        errors = validate_skill(self.make(VALID, refs=("quality-checklist.md", "orphan.md")))
        self.assertIn("not linked from SKILL.md: references/orphan.md", " ".join(errors))

    def test_missing_frontmatter(self):
        self.assertIn("missing YAML frontmatter", " ".join(validate_skill(self.make("# No frontmatter\n"))))


class CheckLinksTest(unittest.TestCase):
    def test_detects_broken_and_ignores_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ok.md").write_text("# ok\n", encoding="utf-8")
            (root / "a.md").write_text(
                "[good](ok.md) [ext](https://example.com) `[code](nope.md)`\n```\n[fenced](nope.md)\n```\n",
                encoding="utf-8",
            )
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(check_links.main(root), 0)
            (root / "b.md").write_text("[bad](missing.md)\n", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(check_links.main(root), 1)
            self.assertIn("b.md: missing.md", out.getvalue())


if __name__ == "__main__":
    unittest.main()
