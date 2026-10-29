#!/usr/bin/env python3
"""Publication source preflight for Slinko's complete Chinese LaTeX edition.

Run after repository checkout, before XeLaTeX. This tests real include
closure and mechanical source integrity, not mathematical truth or appearance.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
from merged_tex import MERGED, CHAPTER_PARTS, CHAPTER_GROUPS, source_position, from_chapters, verify_bundle, verify_endmatter_archive

BOOK = Path(__file__).resolve().parents[1]
MAIN = BOOK / "main.tex"
CHAPTER_DIR = BOOK / "chapters"
FIGURE_DIR = BOOK / "figures"
INPUT = re.compile(r"\\(?:input|include)\{([^{}]+)\}")
BEGIN_END = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")
DISPLAY = re.compile(r"(?<!\\)\\(\[|\])")
BOXED_BAD = re.compile(r"\\boxed(?!\{)")
VERBATIM = re.compile(
    r"\\begin\{(verbatim|Verbatim|lstlisting)\}.*?\\end\{\1\}",
    re.DOTALL,
)

def strip_latex_comments(s: str) -> str:
    """Discard real TeX comments while preserving escaped percent signs."""
    out: list[str] = []
    for line in s.splitlines(keepends=True):
        for i, character in enumerate(line):
            if character != "%":
                continue
            backslashes = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                backslashes += 1
                j -= 1
            if backslashes % 2 == 0:
                out.append(line[:i] + ("\n" if line.endswith("\n") else ""))
                break
        else:
            out.append(line)
    return "".join(out)


def tex_visible(s: str) -> str:
    # Remove verbatim before removing comments, since literal % in verbatim
    # must not comment out subsequent TeX source.
    s = VERBATIM.sub("", s)
    s = strip_latex_comments(s)
    # Distinguish \\[3pt] (tabular newline with spacing) from \[ display.
    s = re.sub(r"\\\\\[[^\]\n]{0,40}\]", "", s)
    return s


def inputs_from(s: str) -> list[str]:
    return INPUT.findall(tex_visible(s))


def run() -> None:
    assert MAIN.is_file(), "main.tex missing"
    assert CHAPTER_DIR.is_dir(), "chapters directory missing"
    master = MAIN.read_text(encoding="utf-8")
    master_refs = inputs_from(master)
    # Merging page-sized TeX files should not reduce logical source coverage.
    # Count each merged ch3/ch4/ch5/ch6 source by its original fragment count, while
    # independently checking exact BEGIN/END boundaries below.
    logical_sources = len(master_refs) + (1 if "chapters/book-endmatter-combined.tex" in master_refs else 0)
    for bundle, fragments in MERGED.items():
        if bundle.startswith(("ch3_", "ch4_", "ch5_", "ch6_", "ch7_", "ch8_", "ch9_")) and f"chapters/{bundle}" in master_refs:
            logical_sources += len(fragments) - 1
    if "chapters/ch11.tex" in master_refs:
        logical_sources += sum(len(MERGED[part]) for part in CHAPTER_PARTS) - 1
    for physical, logical_parts in CHAPTER_GROUPS.items():
        if "chapters/" + physical in master_refs:
            # Preserve both levels of historical identity: physical section
            # bundles and their earlier page-sized subfragments.
            logical_sources += sum(len(MERGED.get(part, [part]))
                                   for part in logical_parts) - 1
    assert logical_sources >= 93, (
        f"only {logical_sources} historical TeX source units survive"
    )
    assert len(master_refs) == len(set(master_refs)), "duplicate master input"
    assert r"\usepackage{multicol}" in master, "bilingual index needs multicol"
    assert r"\begin{document}" in master and r"\end{document}" in master
    assert master.count(r"\tableofcontents") == 1, (
        "real Chinese PDF table of contents must be generated exactly once"
    )
    assert r"\renewcommand{\contentsname}{中文版目录}" in master
    assert master.index(r"\input{chapters/prelims.tex}") < master.index(
        r"\tableofcontents"
    ) < master.index(r"\mainmatter"), (
        "original-print contents and newly generated Chinese contents "
        "must be distinct frontmatter elements"
    )

    required = [
        "chapters/prelims.tex", "chapters/ch1.tex",
        "chapters/ch2_1.tex", "chapters/ch3_1.tex",
        "chapters/ch4_1.tex", "chapters/ch5_1.tex",
        "chapters/ch6_1.tex", "chapters/ch7_1.tex",
        "chapters/ch8_1.tex", "chapters/ch9_1.tex",
        "chapters/ch10_1.tex", "chapters/ch11.tex",
        "chapters/book-endmatter-combined.tex",
    ]
    for name in required:
        assert name in master_refs, f"missing main section: {name}"
    # Chapter 11 has one source, but eight independently verifiable sections.
    assert master_refs.count("chapters/ch11.tex") == 1
    verify_bundle(BOOK, "ch11.tex")
    for bundle in CHAPTER_PARTS:
        assert not (CHAPTER_DIR / bundle).exists(), (
            f"obsolete chapter 11 section still tracked: {bundle}"
        )
        verify_bundle(BOOK, bundle)
        positions = [source_position(BOOK, fragment)
                     for fragment in MERGED[bundle]]
        assert positions == sorted(positions), (
            f"Chapter 11 source order changed: {bundle}"
        )
        for original in MERGED[bundle]:
            assert not (CHAPTER_DIR / original).exists(), (
                f"obsolete split TeX still tracked: {original}"
            )

    # Both early chapters are chapter-wide sources, with original subfiles recoverable.
    for physical, original_parts in CHAPTER_GROUPS.items():
        assert master_refs.count("chapters/" + physical) == 1
        verify_bundle(BOOK, physical)  # also checks each original Git Blob SHA
        for section in original_parts[1:]:
            assert not (CHAPTER_DIR / section).exists(), section
        positions = [source_position(BOOK, section) for section in original_parts]
        assert positions == sorted(positions), (physical, positions)

    # Historical section sources (now often nested under one chapter file)
    # remain individually retrievable with every old page boundary intact.
    for bundle in ("ch3_1.tex", "ch3_2.tex", "ch3_3.tex", "ch3_4.tex",
                   "ch4_1.tex", "ch4_2.tex",
                   "ch5_1.tex", "ch5_2.tex", "ch5_3.tex",
                   "ch6_1.tex", "ch6_2.tex",
                   "ch7_1.tex", "ch7_2.tex", "ch7_3.tex",
                   "ch8_1.tex", "ch8_2.tex", "ch9_2.tex"):
        position = source_position(BOOK, bundle)
        assert position[0] >= 0, bundle
        verify_bundle(BOOK, bundle)
        fragments = MERGED[bundle]
        positions = [source_position(BOOK, filename) for filename in fragments]
        assert positions == sorted(positions), (bundle, positions)
        for filename in fragments:
            assert not (CHAPTER_DIR / filename).exists(), filename

    # Chapter 9 text fragments were merged into their original master files.
    # Source-boundary checks prevent silent section loss or order reversal;
    # the original individual Git blobs remain available in repository history.
    for master_file, originals in {
        "ch9_4_2.tex": ["ch9_4_2.tex", "ch9_4_2_cont.tex", "ch9_4_2_sampling.tex"],
        "ch9_4_4.tex": ["ch9_4_4.tex", "ch9_4_4_tail.tex"],
    }.items():
        body = from_chapters(BOOK, master_file)
        begins = re.findall(r"(?m)^% --- BEGIN ORIGINAL ([^\r\n]+) ---$", body)
        ends = re.findall(r"(?m)^% --- END ORIGINAL ([^\r\n]+) ---$", body)
        assert begins == ends == originals, (master_file, begins, ends)
        for old in originals[1:]:
            assert not (CHAPTER_DIR / old).exists(), f"stale split chapter: {old}"
        assert source_position(BOOK, master_file)[0] >= 0

    verify_endmatter_archive(BOOK)
    assert source_position(BOOK, "ch11_references.tex") < source_position(BOOK, "index_zh.tex"), "bibliography must precede the index"

    seen: set[Path] = set()
    active: set[Path] = set()
    problems: list[str] = []
    summaries = Counter()
    all_labels: dict[str, list[str]] = {}

    def walk(relname: str) -> None:
        rel = Path(relname)
        if rel.is_absolute() or ".." in rel.parts:
            problems.append(f"unsafe TeX include path: {relname}")
            return
        target = BOOK / rel
        if not target.is_file():
            problems.append(f"missing input: {relname}")
            return
        if target in active:
            problems.append(f"recursive input cycle at {relname}")
            return
        if target in seen:
            problems.append(f"input repeated: {relname}")
            return
        seen.add(target)
        active.add(target)

        source = target.read_text(encoding="utf-8")
        if "\ufffd" in source or "\x00" in source:
            problems.append(f"corrupt characters: {relname}")
        clean = tex_visible(source)
        stack: list[str] = []
        for kind, env in BEGIN_END.findall(clean):
            if kind == "begin":
                stack.append(env)
            elif not stack or stack.pop() != env:
                problems.append(f"unmatched environment end {env}: {relname}")
        if stack:
            problems.append(f"unclosed TeX environments: {relname} {stack}")

        math_stack: list[str] = []
        for mark in DISPLAY.findall(clean):
            if mark == "[":
                math_stack.append(mark)
            elif not math_stack:
                problems.append(f"stray display-math closing delimiter: {relname}")
            else:
                math_stack.pop()
        if math_stack:
            problems.append(f"unclosed display math: {relname}")
        if BOXED_BAD.search(clean):
            problems.append(f"unbraced \\boxed token: {relname}")
        for label in re.findall(r"\\label\{([^{}]+)\}", clean):
            all_labels.setdefault(label, []).append(relname)

        summaries["chapter_source_bytes"] += len(source.encode("utf-8"))
        summaries["files_checked"] += 1
        for nested in inputs_from(source):
            walk(nested)
        active.remove(target)

    for name in master_refs:
        walk(name)

    for label, locations in all_labels.items():
        if len(locations) > 1:
            problems.append(f"duplicate \\label{{{label}}}: {locations}")

    all_chapter_tex = set(CHAPTER_DIR.glob("*.tex"))
    all_figure_tex = set(FIGURE_DIR.glob("*.tex"))
    orphan_chapters = sorted(str(p.relative_to(BOOK))
                             for p in all_chapter_tex - seen)
    orphan_figures = sorted(str(p.relative_to(BOOK))
                            for p in all_figure_tex - seen)
    if orphan_chapters:
        problems.append(f"chapter files never included: {orphan_chapters}")
    if orphan_figures:
        problems.append(f"figure files never included: {orphan_figures}")

    # The include graph contains chapter *and* external TikZ figure sources.
    # Former code compared 171+5 reachable source files with just the 171
    # chapter files, causing guaranteed false rejection of a complete book.
    expected = all_chapter_tex | all_figure_tex
    unexpected = sorted(str(p.relative_to(BOOK)) for p in seen - expected)
    if unexpected:
        problems.append(f"unexpected TeX input outside chapters/figures: {unexpected}")
    if summaries["files_checked"] != len(expected):
        problems.append(
            f"{summaries['files_checked']} reachable inputs versus "
            f"{len(all_chapter_tex)} chapters + {len(all_figure_tex)} figures"
        )
    if problems:
        raise AssertionError("\n".join(problems))
    assert summaries["chapter_source_bytes"] >= 700000, "book source unexpectedly truncated"
    assert len(all_figure_tex) >= 5, "some standalone TikZ figures missing"
    print(
        "Slinko source graph and TeX preflight: PASS — "
        f"{len(master_refs)} master inputs; "
        f"{len(all_chapter_tex)} chapter files + {len(all_figure_tex)} "
        f"figure files = {summaries['files_checked']} recursive sources; "
        f"{len(all_labels)} unique labels; "
        f"{summaries['chapter_source_bytes']:,} UTF-8 bytes"
    )


if __name__ == "__main__":
    run()
