#!/usr/bin/env python3
"""Validate skills against the Agent Skills specification and this repository's portability rules.

Spec: https://agentskills.io/specification
Repository rules: links stay inside the skill directory (skills are copied individually),
every reference file is linked from SKILL.md, and descriptions are single-line.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_BODY_LINES = 500


def parse_frontmatter(text):
    """Return (meta, body, error). Supports flat `key: value` pairs plus indented `metadata` entries."""
    if not text.startswith("---\n"):
        return None, None, "missing YAML frontmatter"
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, None, "unterminated YAML frontmatter"
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#") or line[0] in " \t":
            continue  # blank, comment, or nested value of a mapping such as `metadata`
        key, sep, value = line.partition(":")
        if not sep:
            return None, None, f"malformed frontmatter line: {line!r}"
        meta[key.strip()] = value.strip().strip("'\"")
    return meta, text[end + 5:], None


def validate_skill(folder):
    errors = []
    skill = folder / "SKILL.md"
    if not skill.exists():
        return [f"{folder.name}: missing SKILL.md"]
    meta, body, error = parse_frontmatter(skill.read_text(encoding="utf-8"))
    if error:
        return [f"{folder.name}: {error}"]

    name = meta.get("name", "")
    if not name:
        errors.append(f"{folder.name}: missing name")
    elif len(name) > 64 or not NAME_RE.match(name):
        errors.append(f"{folder.name}: name must be 1-64 lowercase letters, digits, and single hyphens")
    elif name != folder.name:
        errors.append(f"{folder.name}: name '{name}' does not match directory")

    description = meta.get("description", "")
    if not description:
        errors.append(f"{folder.name}: missing description")
    elif description in (">", ">-", "|", "|-"):
        errors.append(f"{folder.name}: use a single-line description (the catalog generator requires it)")
    elif len(description) > 1024:
        errors.append(f"{folder.name}: description exceeds 1024 characters ({len(description)})")

    if len(meta.get("compatibility", "")) > 500:
        errors.append(f"{folder.name}: compatibility exceeds 500 characters")
    for key in sorted(set(meta) - ALLOWED_KEYS):
        errors.append(f"{folder.name}: unknown frontmatter key '{key}'")

    if body.count("\n") > MAX_BODY_LINES:
        errors.append(f"{folder.name}: SKILL.md body exceeds {MAX_BODY_LINES} lines; move detail to references/")

    root = folder.resolve()
    linked = set()
    for link in LINK_RE.findall(body):
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = (folder / link.split("#", 1)[0]).resolve()
        if not target.is_relative_to(root):
            errors.append(f"{folder.name}: link escapes the skill directory: {link}")
        elif not target.exists():
            errors.append(f"{folder.name}: broken link: {link}")
        else:
            linked.add(target)

    references = folder / "references"
    if references.is_dir():
        for ref in sorted(references.rglob("*.md")):
            if ref.resolve() not in linked:
                errors.append(f"{folder.name}: reference not linked from SKILL.md: {ref.relative_to(folder)}")
    return errors


def main():
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    errors = [e for folder in folders for e in validate_skill(folder)]
    if errors:
        print("Skill validation failed:")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"Validated {len(folders)} skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
