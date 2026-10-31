#!/usr/bin/env python3
"""Editorial language and terminology audit for the reader-facing TeX manuscript.

Default mode reports remaining issues without hiding source or blocking mathematical
source QA. Use --strict for the final publication gate after review.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK_DIRS = ("chapters", "solutions", "appendices", "frontmatter")
DRAFT_PHRASES = re.compile(
    r"草稿|旧中文|旧译稿|旧中文版|上一版|本轮|本批|下一断点|待补录|"
    r"待终校|待复核|待核验|文字抽取|OCR|源页确认|版本说明|初录|"
    r"译校|待独立终核|原著原印已高清核实|未完全解出"
)
NONSTANDARD_TERMS = {
    "傅立叶": "傅里叶",
    "Green氏函数": "格林函数",
    "海森堡氏群": "海森堡群",
    "Fourier": "傅里叶",
    "Laplace": "拉普拉斯",
    "Hilbert": "希尔伯特",
    "Schwartz": "施瓦茨",
    "Plancherel": "普朗歇雷尔",
    "Dirac": "狄拉克",
    "Dirichlet": "狄利克雷",
    "Parseval": "帕塞瓦尔",
    "Poisson": "泊松",
}


def manuscript_files() -> list[Path]:
    paths: list[Path] = []
    for folder in BOOK_DIRS:
        paths.extend(sorted((ROOT / folder).glob("*.tex")))
    paths.extend([ROOT / "main.tex", ROOT / "cover-design.tex", ROOT / "book-style.tex"])
    return paths


def check() -> int:
    findings: list[tuple[str, int, str, str]] = []
    checked = 0
    for path in manuscript_files():
        if not path.is_file():
            raise FileNotFoundError(f"Missing TeX input: {path}")
        checked += 1
        for line_number, raw_line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            # Ignore comments and TeX input paths, not source text or mathematics.
            line = re.split(r"(?<!\\)%", raw_line, maxsplit=1)[0].strip()
            if not line:
                continue
            term_line = re.sub(
                r"\\(?:input|include|includegraphics)\{[^{}]*\}", "", line
            )
            for match in DRAFT_PHRASES.finditer(line):
                findings.append(
                    (str(path.relative_to(ROOT)), line_number, "draft", match.group())
                )
            for variant, preferred in NONSTANDARD_TERMS.items():
                # Keep author names and published titles in the original-language bibliography.
                if path.name in {"source-bibliography.tex", "original-publication-data.tex"}:
                    continue
                if variant in term_line:
                    findings.append(
                        (
                            str(path.relative_to(ROOT)),
                            line_number,
                            "terminology",
                            f"{variant} -> {preferred}",
                        )
                    )
    print(f"EDITORIAL: scanned {checked} manuscript TeX files")
    for path, line, kind, description in findings:
        print(f"EDITORIAL {kind}: {path}:{line}: {description}")
    print(f"EDITORIAL: {len(findings)} remaining phrase occurrences")
    if findings and "--strict" in sys.argv:
        print("FAIL: publication editorial gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(check())
