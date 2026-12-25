#!/usr/bin/env python3
"""Fail when a document links to a file that does not exist."""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP = ("docs/archive/", "docs/problem/", "progress.md")   # kept as they were written
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)")


def broken_links() -> list[str]:
    listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"], cwd=ROOT,
                            capture_output=True, text=True, check=True).stdout.splitlines()
    return [f"{name}: {target}" for name in listed if not name.startswith(SKIP) and (ROOT / name).exists()
            for target in LINK.findall((ROOT / name).read_text(encoding="utf-8"))
            if not ((ROOT / name).parent / target).exists()]


if __name__ == "__main__":
    found = broken_links()
    print("\n".join(found) or "all document links resolve")
    sys.exit(bool(found))
