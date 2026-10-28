#!/usr/bin/env python3
"""Check only newly added source lines; never rewrite existing translation or math."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

EXTENSIONS = {
    ".tex", ".cls", ".sty", ".bib", ".py", ".js",
    ".json", ".yml", ".yaml", ".sh", ".md",
}
YAML = {".yml", ".yaml"}
HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def issues_for_line(path: str, line: str) -> list[str]:
    errors = []
    suffix = Path(path).suffix.lower()
    prefix = line[:len(line) - len(line.lstrip(" \t"))]
    if "\r" in line:
        errors.append("CR character; use LF")
    if "\t" in prefix:
        errors.append("tab in indentation; use spaces")
    if suffix in YAML and prefix and len(prefix) % 2:
        errors.append("YAML indentation is not a multiple of two spaces")
    if line.endswith((" ", "\t")):
        hard_break = suffix == ".md" and line.endswith("  ") and not line.endswith("   ")
        if not hard_break:
            errors.append("trailing whitespace")
    return errors


def added_lines(diff: str):
    number = None
    for line in diff.split("\n"):
        match = HUNK.match(line)
        if match:
            number = int(match.group(1))
        elif number is not None and line.startswith("+"):
            yield number, line[1:]
            number += 1
        elif number is not None and line.startswith(" "):
            number += 1


def lacks_added_final_newline(diff: str) -> bool:
    """Flag a missing LF only when it belongs to newly added source text."""
    in_hunk = False
    previous_kind = None
    for line in diff.split("\n"):
        if line.startswith("diff --git "):
            in_hunk = False
            previous_kind = None
        elif line.startswith("@@ "):
            in_hunk = True
            previous_kind = None
        elif in_hunk and line.startswith(("+", "-", " ")):
            previous_kind = line[0]
        elif in_hunk and line == r"\ No newline at end of file":
            if previous_kind == "+":
                return True
    return False


def git(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    ).stdout


def inspect_changes(base: str, head: str) -> list[str]:
    raw_names = git("diff", "--no-ext-diff", "--name-only", "-z",
                    "--diff-filter=ACMR", base, head).split(b"\0")
    errors = []
    for raw in filter(None, raw_names):
        path = raw.decode("utf-8", errors="surrogateescape")
        if Path(path).suffix.lower() not in EXTENSIONS:
            continue
        patch = git("diff", "--no-ext-diff", "--no-color", "--unified=0",
                    "--diff-filter=ACMR", base, head, "--", path).decode(
                        "utf-8", errors="replace")
        for number, content in added_lines(patch):
            for issue in issues_for_line(path, content):
                errors.append(f"{path}:{number}: {issue}")
        if lacks_added_final_newline(patch):
            errors.append(f"{path}: missing final LF newline")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="base commit")
    parser.add_argument("--head", default="HEAD", help="checked commit")
    args = parser.parse_args()
    try:
        errors = inspect_changes(args.base, args.head)
    except subprocess.CalledProcessError as exc:
        print(f"git diff failed: {exc.stderr.decode(errors='replace')}", file=sys.stderr)
        return 2
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f"FAIL: {len(errors)} changed-line format issues", file=sys.stderr)
        return 1
    print("OK: changed TeX and non-TeX source lines pass whitespace checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
