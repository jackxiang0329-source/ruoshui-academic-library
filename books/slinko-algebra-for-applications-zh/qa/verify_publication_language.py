#!/usr/bin/env python3
"""Publication language/terminology/cover source gate for the Slinko translation.

A full-book mechanical check: no draft-stage wording in *reader-visible*
TeX, official glossary spellings agree with section titles / printed TOC /
subject index, and the vector-only TikZ cover is connected to main.tex.

This gate cannot certify natural Chinese prose or the actual rendered PDF;
those require a separate editorial and page-by-page visual review.
"""
from __future__ import annotations

import csv
from pathlib import Path
import re
from merged_tex import from_chapters

BOOK = Path(__file__).resolve().parents[1]
CHAPTERS = BOOK / "chapters"
READER_FILES = sorted(CHAPTERS.glob("*.tex"))

# These are workflow phrases, not mathematical words. "待证"/"待求" in
# ordinary exercises, the author's genuine first-person preface, and
# historically faithful errata are deliberately not prohibited.
FORBIDDEN = (
    "本译稿", "旧译稿", "前稿", "此前译稿", "先前译稿",
    "目前译稿", "本次修订", "本次将", "本轮",
    "待修订", "待重绘", "草稿待补", "译校独立核验",
    "尚待排版", "待补图", "临时占位", "TODO", "FIXME",
)
STYLE = {
    "Reed-Solomon Code": "里德—所罗门码",
    "Huffman Code": "霍夫曼码",
    "Huffman Optimal Code": "霍夫曼最优码",
    "Stirling's Formula": "斯特林公式",
    "Stirling Formula": "斯特林公式",
    "Frameproof Code": "防诬陷码",
    "Identifiable Parent Property": "可识别亲本性质",
    "Hamming Distance": "汉明距离",
    "Maximum Likelihood Decoding": "最大似然解码",
    "Nearest Neighbour Decoding": "最近邻解码",
}


def prose_only(source: str) -> str:
    """Exclude code samples and TeX comments, never drop book footnotes."""
    source = re.sub(
        r"\\begin\{(?:verbatim|Verbatim|lstlisting)\}.*?"
        r"\\end\{(?:verbatim|Verbatim|lstlisting)\}",
        "", source, flags=re.DOTALL,
    )
    lines: list[str] = []
    for line in source.splitlines():
        # The first unescaped % begins a LaTeX comment.
        line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        lines.append(line)
    return "\n".join(lines)


def check_draft_language() -> int:
    assert READER_FILES and sum(f.stat().st_size for f in READER_FILES) >= 700000, (
        "book chapters missing/truncated: language QA must inspect the entire source"
    )
    failures: list[str] = []
    for file in READER_FILES:
        text = prose_only(file.read_text(encoding="utf-8"))
        for phrase in FORBIDDEN:
            for m in re.finditer(re.escape(phrase), text):
                line = text.count("\n", 0, m.start()) + 1
                failures.append(f"{file.name}:{line}: {phrase}")
    assert not failures, (
        "draft/work-log phrases leaked into the publication book:\n"
        + "\n".join(failures[:100])
    )
    return len(READER_FILES)


def check_glossary_and_crossrefs() -> int:
    with (BOOK / "TERMS.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream, strict=True))
    assert rows[0] == ["English", "规范简体中文", "备注"]
    assert all(len(row) == 3 for row in rows)
    names = [row[0].strip().casefold() for row in rows[1:]]
    assert len(names) == len(set(names)), "duplicate English terms"
    lookup = {english: chinese for english, chinese, _note in rows[1:]}
    for english, expected in STYLE.items():
        assert lookup.get(english) == expected, (
            f"terminology {english}: expected {expected!r}, "
            f"got {lookup.get(english)!r}"
        )

    def source(file: str) -> str:
        return from_chapters(BOOK, file)

    structure = (
        ("7.2.2", "里德—所罗门码（RS码）", "ch7_2_2.tex"),
        ("8.1.3", "霍夫曼最优码", "ch8_1_3.tex"),
    )
    prelims = source("prelims.tex")
    for number, heading, file in structure:
        # Require the exact same name in the original-page TOC and section.
        assert rf"\tocline{{{number}}}{{{heading}}}" in prelims
        assert rf"\subsection{{{heading}}}" in source(file)
    assert r"\SIndex{里德—所罗门码}{Reed--Solomon (RS) code}{224}" in source(
        "index_zh_code.tex"
    )
    compression_index = source("index_zh_compression.tex")
    assert r"\SIndex{霍夫曼最优码}" in compression_index
    assert r"\section{斯特林公式}" in source("ch10_1.tex")
    for bad in ("防栽赃码", "防栽脏码", "具有可识别父集性质"):
        assert bad not in prelims, f"obsolete Chinese mathematical term: {bad}"
    return len(rows) - 1


def check_cover() -> None:
    main = (BOOK / "main.tex").read_text(encoding="utf-8")
    cover = (CHAPTERS / "cover.tex").read_text(encoding="utf-8")
    assert main.count(r"\input{chapters/cover.tex}") == 1
    assert main.index(r"\begin{document}") < main.index(
        r"\input{chapters/cover.tex}"
    ) < main.index(r"\frontmatter")
    assert r"\begin{titlepage}" in cover
    assert r"\end{titlepage}" in cover
    assert r"\begin{tikzpicture}[remember picture,overlay]" in cover
    assert "应用代数" in cover and "Arkadii Slinko" in cover
    assert "中文译本" in cover
    assert r"\includegraphics" not in cover
    assert r"\tableofcontents" in main, "Chinese dynamic TOC missing"
    # A mathematical publisher imprint/translation credit must not be invented.
    assert "Springer Nature 出版" not in cover and "译者：" not in cover


def main() -> None:
    n = check_draft_language()
    entries = check_glossary_and_crossrefs()
    check_cover()
    print(
        "Slinko publication-language SOURCE PASS: "
        f"{n} TeX sources checked; {entries} consistent glossary entries; "
        "mathematical index and original-page TOC consistent; "
        "vector TikZ cover linked."
    )
    print(
        "NOTICE: this is NOT proof of full literary editing, XeLaTeX "
        "completion, copyright clearance, or printed-PDF quality."
    )


if __name__ == "__main__":
    main()
