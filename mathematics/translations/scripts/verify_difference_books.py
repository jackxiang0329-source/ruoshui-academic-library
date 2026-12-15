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


def frontmatter_part(book: Path, rel: str) -> str:
    """Read an original source unit from its marked consolidated front matter."""
    consolidated = book / "frontmatter.tex"
    require(consolidated.is_file(), f"{book.name}: no consolidated frontmatter.tex")
    content = consolidated.read_text(encoding="utf-8")
    begin = f"% ===== BEGIN {rel} ====="
    end = f"% ===== END {rel} ====="
    require(content.count(begin) == 1 and content.count(end) == 1,
            f"{book.name}: missing or duplicated front-matter segment {rel}")
    return content.split(begin, 1)[1].split(end, 1)[0]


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
        require(r"\input{frontmatter.tex}" in main,
                f"{book.name}: missing consolidated frontmatter.tex")
        require(frontmatter_part(book, "frontmatter/bibliographic-note.tex").strip(),
                f"{book.name}: empty source bibliographic colophon")
        visited = walk_inputs(book)
        # Keep source-only trees free of unused TeX fragments.
        sources = set(book.glob("*.tex"))
        for dirname in ("chapters", "frontmatter", "figures", "tables"):
            folder = book / dirname
            if folder.is_dir():
                sources.update(folder.rglob("*.tex"))
        orphaned = sorted(str(p.relative_to(book)) for p in sources - visited)
        require(not orphaned, f"{book.name}: unreferenced TeX fragments: {orphaned}")
        print(f"{book.name}: {len(visited)} reachable TeX inputs, 0 unreferenced fragments")
        # Verify consolidated chapters, absence of orphaned fragments, and the
        # one-to-one map of historical TeX components to BEGIN/END source markers.
        expected_chapters = 10 if book == E else 9
        expected_sources = 18 if book == E else 14
        expected_merged = 104 if book == E else 106
        chapters = sorted(p.name for p in (book / "chapters").glob("chapter-*.tex"))
        expected_names = [f"chapter-{i:02d}.tex" for i in range(1, expected_chapters + 1)]
        require(chapters == expected_names, f"{book.name}: chapter consolidation differs")
        require(len(visited) == expected_sources, f"{book.name}: wrong TeX file count")
        combined = "\n".join(p.read_text(encoding="utf-8") for p in sorted(visited))
        begin = re.findall(r"(?m)^% ===== BEGIN (.+?\.tex) =====$", combined)
        end = re.findall(r"(?m)^% ===== END (.+?\.tex) =====$", combined)
        require(len(begin) == expected_merged and len(set(begin)) == expected_merged,
                f"{book.name}: original source markers missing/duplicated")
        require(sorted(begin) == sorted(end), f"{book.name}: unbalanced original source boundaries")
        labels = re.findall(r"\\label\{([^}]+)\}",
                            "\n".join(re.sub(r"(?<!\\)%.*", "", line)
                                      for line in combined.splitlines()))
        require(len(labels) == len(set(labels)), f"{book.name}: duplicated LaTeX labels")
        print(f"{book.name}: {len(visited)} TeX files, {expected_chapters} chapters, "
              f"{expected_merged} archived source units, no duplicate labels")

    e = (E / "chapters" / "index-zh-english.tex").read_text(encoding="utf-8")
    n = sum(line.startswith(r"\noindent\hangindent=") for line in e.splitlines())
    require(n == 702, f"Elaydi index row count {n} != 702")
    require(e.count(r"\textit{(") == 701, "Elaydi translated index entries must total 701 + one symbolic term")
    require(r"\begin{multicols}{2}" in e and r"\end{multicols}" in e,
            "Elaydi index columns missing")
    finance = (M / "chapters" / "chapter-07.tex").read_text(encoding="utf-8")
    for label in (r"\label{tab:mickens-7.1}", r"\label{tab:mickens-7.2}"):
        require(label in finance, f"Mickens financial table lost: {label}")
    require(r"\input{tables/" not in finance,
            "Mickens financial tables still split into legacy source files")
    mmain = (M / "main.tex").read_text(encoding="utf-8")
    require(r"\usepackage{longtable}" in mmain, "Mickens longtable package absent")
    cat = frontmatter_part(M, "frontmatter/original-figure-table-lists.tex")
    chunks = cat.split(r"\begin{longtable}")
    require(len(chunks) == 3, "Expected separate original figure/table lists")
    figures = count_catalogue_rows(chunks[1])
    tables = count_catalogue_rows(chunks[2])
    require((figures, tables) == (54, 9),
            f"Mickens original catalogue row counts {(figures, tables)}")
    for b, expected in [(E, 61), (M, 71)]:
        s = frontmatter_part(b, "frontmatter/original-contents-concordance.tex")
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
        raw_items = sum(x.startswith(r"\item ") for x in source.splitlines())
        titles = source.count(r"\textbf{中文题名（检索译名）：}")
        require(raw_items == expected and titles == expected,
                f"{b.name}: bilingual reference mismatch {raw_items}/{titles} expected {expected}")
        # 中文题录必须在正式主稿中引用，而非依赖历史独立预览入口。
        main = (b / "main.tex").read_text(encoding="utf-8")
        require((r"\input{" + rel + "}") in main,
                f"{b.name}: bilingual bibliography missing from main.tex")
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
