#!/usr/bin/env python3
"""Check that relative links in all Markdown files resolve to existing files.

shortcut: anchors (#section) and external URLs are not checked; add an external checker
such as lychee in CI if broken external links become a problem.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.M | re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
SKIP_DIRS = {".git", "node_modules", ".serena"}


def broken_links(path):
    text = INLINE_CODE_RE.sub("", FENCE_RE.sub("", path.read_text(encoding="utf-8")))
    for link in LINK_RE.findall(text):
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if not (path.parent / link.split("#", 1)[0]).exists():
            yield link


def main(root=ROOT):
    files = [p for p in sorted(root.rglob("*.md")) if not SKIP_DIRS & set(p.relative_to(root).parts)]
    errors = [f"{p.relative_to(root)}: {link}" for p in files for link in broken_links(p)]
    if errors:
        print("Broken relative links:")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"Checked links in {len(files)} Markdown files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
