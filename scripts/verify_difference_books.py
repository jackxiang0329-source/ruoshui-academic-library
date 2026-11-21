#!/usr/bin/env python3
"""Structure guard for the two difference-equation ElegantBook translations.

Only verifies source completeness on disk. PDF build/visual checks are separate.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / "books" / "elaydi-difference-equations-zh"
M = ROOT / "books" / "mickens-difference-equations-zh"


def require(cond: bool, message: str) -> None:
    if not cond:
        raise AssertionError(message)


def walk_inputs(book: Path) -> set[Path]:
    visited: set[Path] = set()
    stack = [book / "main.tex"]
    while stack:
        current = stack.pop()
        require(current.is_file(), f"Missing TeX input: {current}")
        if current in visited:
            continue
        visited.add(current)
        content = current.read_text(encoding="utf-8")
        for raw in content.splitlines():
            row = raw.split("%", 1)[0]  # direct \input statements only
            for match in re.finditer(r"\\(?:input|include)\{([^}]+)\}", row):
                target = match.group(1)
                if "\\" in target or "#" in target:
                    continue  # computed path; let XeLaTeX validate
                p = (book / target).with_suffix(".tex") if not target.endswith(".tex") else book / target
                if p.is_file() and p != current:
                    stack.append(p)
                elif target.startswith(("chapters/", "frontmatter/", "figures/")):
                    require(False, f"Missing source {target} referenced by {current}")
    return visited


def count_catalogue_rows(s: str) -> int:
    return sum(1 for line in s.splitlines()
               if re.match(r"^(?:[0-9]+\.)+[0-9]+(?:\([a-z]\))?\s*&\s*", line))


def check() -> None:
    for book in (E, M):
        main = (book / "main.tex").read_text(encoding="utf-8")
        require(r"{elegantbook}" in main, f"{book.name}: not ElegantBook")
        require((book / "elegantbook.cls").is_file(), f"{book.name}: missing class")
        require(r"\usepackage{longtable}" in main or r"\usepackage{multicol,longtable}" in main,
                f"{book.name}: longtable package missing")
        require(r"\input{frontmatter/original-contents-concordance.tex}" in main,
                f"{book.name}: missing original contents concordance")
        require(r"\input{frontmatter/bibliographic-note.tex}" in main,
                f"{book.name}: missing colophon")
        visited = walk_inputs(book)
        print(f"{book.name}: {len(visited)} reachable TeX inputs")
    e = (E / "chapters" / "index-zh-english.tex").read_text(encoding="utf-8")
    n = sum(line.startswith(r"\noindent\hangindent=") for line in e.splitlines())
    require(n == 702, f"Elaydi index row count {n} != 702")
    require(e.count(r"\textit{(") == 701, "Elaydi translated index entries must total 701 + one symbolic term")
    require(r"\begin{multicols}{2}" in e and r"\end{multicols}" in e,
            "Elaydi index columns missing")
    mmain = (M / "main.tex").read_text(encoding="utf-8")
    require(r"\usepackage{longtable}" in mmain, "Mickens longtable package absent")
    cat = (M / "frontmatter" / "original-figure-table-lists.tex").read_text(encoding="utf-8")
    chunks = cat.split(r"\begin{longtable}")
    require(len(chunks) == 3, "Expected separate original figure/table lists")
    figures = count_catalogue_rows(chunks[1])
    tables = count_catalogue_rows(chunks[2])
    require((figures, tables) == (54, 9),
            f"Mickens original catalogue row counts {(figures, tables)}")
    for b, expected in [(E, 61), (M, 71)]:
        s = (b / "frontmatter" / "original-contents-concordance.tex").read_text(encoding="utf-8")
        found = sum(bool(re.match(r"^\d+\.\d+\s*&", line)) for line in s.splitlines())
        require(found == expected, f"{b.name}: expected {expected} main section rows, got {found}")
        require(s.count(r"\begin{longtable}") == 1 and s.count(r"\end{longtable}") == 1,
                f"{b.name}: original contents longtable unbalanced")
        # Only the original printed section numbers should occupy the first table column.
        numbers = [line.split("&", 1)[0].strip() for line in s.splitlines()
                   if re.match(r"^\d+\.\d+\s*&", line)]
        require(len(set(numbers)) == len(numbers), f"{b.name}: duplicated section IDs")
    print(f"Elaydi: 61 sections + 702 original-index entries; Mickens: 71 sections, {figures} figures, {tables} tables")
    for b, rel, expected in [
        (E, "chapters/references-original.tex", 148),
        (M, "chapters/bibliography-original.tex", 57),
    ]:
        source = (b / rel).read_text(encoding="utf-8")
        raw_items = sum(x.startswith(r"\\item ") for x in source.splitlines())
        titles = source.count(r"\\textbf{中文题名（检索译名）：}")
        require(raw_items == expected and titles == expected,
                f"{b.name}: bilingual reference mismatch {raw_items}/{titles} expected {expected}")
        preview = (b / "builds" / "batch31-bibliography-elegantbook.tex").read_text(encoding="utf-8")
        require(r"{elegantbook}" in preview and
                (r"\\input{" + rel + "}") in preview,
                f"{b.name}: bilingual ElegantBook preview entrypoint incomplete")
    mrefs = (M / "chapters" / "bibliography-original.tex").read_text(encoding="utf-8")
    require(not re.search(r"\b[A-Za-z]{2,}-\s+[A-Za-z]{2,}\b", mrefs),
            "Mickens bibliography retains PDF line-break hyphenation artifacts")
    print("Bilingual source titles checked: Elaydi 148/148, Mickens 57/57")
    print("Source-map check passed; actual XeLaTeX and PDF QA still required")


if __name__ == "__main__":
    try:
        check()
    except (AssertionError, OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
