#!/usr/bin/env python3
"""Source-faithful, file-only checks for the Icons of Mathematics backmatter.

Runs with Python 3 standard library and creates no files.
Checks structural completeness and textual source alignment, not mathematical
validity, final Chinese pagination, visual figure crops, or XeLaTeX compilation.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BACK = ROOT / "backmatter"
CHALLENGE_COUNTS = [7, 6, 10, 9, 7, 10, 13, 7, 7, 6, 11, 10, 5, 7, 7, 10, 6, 8, 6, 6]


def fail(message):
    raise ValueError(message)


def lines_from(path, macro):
    content = path.read_text(encoding="utf-8").splitlines()
    prefix = "\\" + macro + "{"
    found = []
    for lineno, line in enumerate(content, 1):
        if line.startswith(prefix):
            if not line.endswith("}"):
                fail(f"{path}:{lineno}: unterminated {macro}")
            found.append(line[len(prefix):-1])
    return found


def group(text, at):
    if at >= len(text) or text[at] != "{":
        fail(f"Expected opening brace at offset {at}: {text[:80]}")
    depth = 1
    start = at + 1
    i = start
    while i < len(text):
        if text[i] == "{" and (i == 0 or text[i-1] != "\\"):
            depth += 1
        elif text[i] == "}" and (i == 0 or text[i-1] != "\\"):
            depth -= 1
            if depth == 0:
                return text[start:i], i + 1
        i += 1
    fail("Unbalanced braces in index entry")


def bilingual(path):
    prefix = r"\cnsourceindexentry"
    result = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith(prefix + "{"):
            continue
        zh, i = group(line, len(prefix))
        english, i = group(line, i)
        if i != len(line) or not zh.strip() or not english.strip():
            fail(f"{path}:{lineno}: malformed or empty bilingual entry")
        result.append((zh, english))
    return result


def verify():
    source_paths = [BACK / "source-index-a-m.tex", BACK / "source-index-m-z.tex"]
    bilingual_paths = [BACK / "index-zh-a-m.tex", BACK / "index-zh-m-z.tex"]
    sources = [lines_from(p, "origindexentry") for p in source_paths]
    pairs = [bilingual(p) for p in bilingual_paths]
    expected = [198, 156]
    for j, count in enumerate(expected):
        if len(sources[j]) != count or len(pairs[j]) != count:
            fail(f"Part {j+1}: source/bilingual counts differ from {count}")
        for k, (zh, en) in enumerate(pairs[j], 1):
            if en != sources[j][k-1]:
                fail(f"Part {j+1} entry {k}: original English term/page mismatch")
    if sum(map(len, sources)) != 354:
        fail("Original source index must contain 354 corrected entries")

    bib_parts = [BACK / name for name in (
        "refs-01-a-e.tex", "refs-02-f-n.tex", "refs-03-o-y.tex"
    )]
    ref_counts = [len(lines_from(p, "refentry")) for p in bib_parts]
    if ref_counts != [56, 61, 43]:
        fail(f"Bibliography records differ from original 160: {ref_counts}")

    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    index_main = (BACK / "source-index.tex").read_text(encoding="utf-8")
    for item in ("references", "source-index", "about-authors"):
        if rf"\input{{backmatter/{item}}}" not in main:
            fail(f"main.tex missing backmatter/{item}")
    for item in ("index-zh-a-m", "index-zh-m-z"):
        if rf"\input{{backmatter/{item}}}" not in index_main:
            fail(f"source-index.tex missing bilingual file {item}")
    if "原书页码" not in index_main or "不是" not in index_main:
        fail("Source-page index must prominently distinguish original from Chinese pagination")

    total = 0
    for ch, count in enumerate(CHALLENGE_COUNTS, 1):
        path = ROOT / "solutions" / f"sol{ch:02}.tex"
        content = path.read_text(encoding="utf-8")
        got = [(int(a), int(b)) for a, b in re.findall(
            r"\\paragraph\{(\d+)\.(\d+)\.\}", content
        )]
        expected_ids = [(ch, k) for k in range(1, count+1)]
        if got != expected_ids:
            fail(f"{path}: expected {expected_ids}, got {got}")
        total += len(got)
    if total != 158:
        fail(f"Expected 158 solved original challenges, found {total}")

    print("Backmatter structural QA passed:"
          " 160 references; 354 bilingual index entries aligned with their"
          " original English terms/page numbers; 20 solution chapters / 158 questions.")
    print("NOTE: Chinese-edition pagination, image resources and XeLaTeX are NOT verified.")


if __name__ == "__main__":
    try:
        verify()
    except (OSError, ValueError) as error:
        print(f"Backmatter QA FAILED: {error}", file=sys.stderr)
        sys.exit(1)
