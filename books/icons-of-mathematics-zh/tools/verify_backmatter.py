#!/usr/bin/env python3
"""Source-faithful, file-only checks for the Icons of Mathematics backmatter.

Runs with Python 3 standard library and creates no files.
Checks structural completeness and textual source alignment, not mathematical
validity, final Chinese pagination, visual figure crops, or XeLaTeX compilation.
"""
from pathlib import Path
import re
import sys
from verify_book_bundles import recover, verify as verify_bundles

ROOT = Path(__file__).resolve().parents[1]
BACK = ROOT / "backmatter"
CHALLENGE_COUNTS = [7, 6, 10, 9, 7, 10, 13, 7, 7, 6, 11, 10, 5, 7, 7, 10, 6, 8, 6, 6]


def fail(message):
    raise ValueError(message)


def lines_from(path, macro):
    content = (recover(str(path.relative_to(ROOT))) if path.name == "references.tex"
               else path.read_text(encoding="utf-8")).splitlines()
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
    verify_bundles()
    sources = lines_from(BACK / "source-index-original.tex", "origindexentry")
    pairs = bilingual(BACK / "index-zh.tex")
    if len(sources) != 354 or len(pairs) != 354:
        fail(f"Index must contain 354 aligned entries: {len(sources)} / {len(pairs)}")
    for k, (zh, en) in enumerate(pairs, 1):
        if en != sources[k - 1]:
            fail(f"Index entry {k}: original English term/page mismatch")

    ref_counts = len(lines_from(BACK / "references.tex", "refentry"))
    if ref_counts != 160:
        fail(f"Bibliography records differ from original 160: {ref_counts}")

    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    index_main = recover("backmatter/source-index.tex")
    if main.count(r"\input{backmatter/book-endmatter-combined}") != 1:
        fail("main.tex missing combined source bibliography/index/biographies")
    for item in ("index-zh",):
        if rf"\input{{backmatter/{item}}}" not in index_main:
            fail(f"source-index.tex missing bilingual file {item}")
    if "原书页码" not in index_main or "不是" not in index_main:
        fail("Source-page index must prominently distinguish original from Chinese pagination")

    total = 0
    for start_ch in (1, 6, 11, 16):
        path = ROOT / "solutions" / f"sol{start_ch:02}.tex"
        content = path.read_text(encoding="utf-8")
        got = [(int(a), int(b)) for a, b in re.findall(
            r"\\paragraph\{(\d+)\.(\d+)\.\}", content
        )]
        expected_ids = [
            (ch, k)
            for ch in range(start_ch, start_ch + 5)
            for k in range(1, CHALLENGE_COUNTS[ch - 1] + 1)
        ]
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
