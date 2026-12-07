#!/usr/bin/env python3
"""Checks that relative links in tracked Markdown files resolve."""

import re
import subprocess
import sys
from pathlib import Path

LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#+\s+(.*)")
SKIP = ("http://", "https://", "mailto:")


def slug(heading: str) -> str:
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors(path: Path) -> set[str]:
    return {
        slug(m.group(1))
        for line in path.read_text().splitlines()
        if (m := HEADING.match(line))
    }


def main() -> int:
    root = Path(
        subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], text=True
        ).strip()
    )
    files = subprocess.check_output(
        ["git", "ls-files", "*.md"], cwd=root, text=True
    ).split()
    errors = []

    for name in files:
        if "third_party/" in name:
            continue
        source = root / name
        for match in LINK.finditer(source.read_text()):
            target = match.group(1)
            if target.startswith(SKIP):
                continue
            path, _, anchor = target.partition("#")
            resolved = (source.parent / path).resolve() if path else source
            if not resolved.exists():
                errors.append(f"{name}: missing file {target}")
            elif (
                anchor and resolved.suffix == ".md" and anchor not in anchors(resolved)
            ):
                errors.append(f"{name}: missing heading {target}")

    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
