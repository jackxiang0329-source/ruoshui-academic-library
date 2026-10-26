#!/usr/bin/env python3
"""Conservative editorial-language preflight for the Chinese book.

Only inspects PRINTABLE LaTeX source.  This is not a semantic translation
review, a proof verifier, or a XeLaTeX compilation.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE_FILES = [
    ROOT / "main.tex",
    ROOT / "cover-design.tex",
    *sorted((ROOT / "chapters").glob("*.tex")),
    *sorted((ROOT / "figures").glob("*.tex")),
]

# These are workflow/proofreading instructions, not finished-book prose.
# Mathematical qualifications such as "cannot be proved without ..." are
# deliberately *not* forbidden: they are part of accurate mathematics.
UNPUBLISHED_MARKERS = (
    "译校注", "译校说明", "本轮", "本次质检", "质检台账",
    "本译稿", "本稿", "草稿", "初稿", "尚待核对", "待核验",
    "未复绘", "留待终审", "第六批", "PDF文本抽取",
)

def without_comments(line: str) -> str:
    """Drop TeX comments at '%' unless preceded by an odd backslash run."""
    for i, char in enumerate(line):
        if char != "%":
            continue
        j = i - 1
        while j >= 0 and line[j] == "\\":
            j -= 1
        if (i - 1 - j) % 2 == 0:
            return line[:i]
    return line

def check_file(file: Path):
    issues = []
    for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
        printable = without_comments(line)
        for marker in UNPUBLISHED_MARKERS:
            if marker in printable:
                issues.append((file.relative_to(ROOT), number, marker))
    return issues

def main() -> int:
    missing = [p for p in SOURCE_FILES if not p.is_file()]
    if missing:
        for file in missing:
            print(f"missing LaTeX source: {file}", file=sys.stderr)
        return 1
    issues = [issue for file in SOURCE_FILES for issue in check_file(file)]
    for file, number, marker in issues:
        print(f"{file}:{number}: editorial-stage phrase in print content: {marker}",
              file=sys.stderr)
    if issues:
        print(f"Editorial preflight failed ({len(issues)} instances).", file=sys.stderr)
        return 1
    print(f"Editorial preflight passed: checked {len(SOURCE_FILES)} LaTeX sources.")
    print("This check does not verify term correctness, typography, or PDF compilation.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
