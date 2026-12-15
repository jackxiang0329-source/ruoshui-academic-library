#!/usr/bin/env python3
"""Post-compile PDF preflight for the complete Slinko Chinese translation.

Usage: python3 qa/verify_compiled_pdf.py main.pdf

Runs only after an ACTUAL completed XeLaTeX build. Extracts the real compiled
PDF, verifies A4 geometry and complete backmatter, and reports remaining
line-overflow warnings. This does not replace a human page-by-page visual QA.
Requires poppler-utils (pdfinfo and pdftotext).
"""
from __future__ import annotations

from pathlib import Path
import re
import shutil
import subprocess
import sys


def command(*args: str) -> str:
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(
            f"command {' '.join(args)} failed {result.returncode}: "
            f"{result.stderr[-1800:]}"
        )
    return result.stdout


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: verify_compiled_pdf.py path/to/main.pdf")
    pdf = Path(sys.argv[1]).resolve()
    assert pdf.is_file(), f"compiled book PDF not found: {pdf}"
    assert pdf.stat().st_size > 200_000, "PDF suspiciously small; likely incomplete"
    for tool in ("pdfinfo", "pdftotext", "pdffonts"):
        assert shutil.which(tool), f"{tool} missing; install poppler-utils"

    info = command("pdfinfo", str(pdf))
    m = re.search(r"^Pages:\s*(\d+)", info, flags=re.MULTILINE)
    assert m, "pdfinfo did not report a page count"
    pages = int(m.group(1))
    assert 100 <= pages <= 1800, (
        f"unexpected {pages} pages; check complete compilation/layout"
    )
    assert re.search(
        r"^Page size:\s*59[45-6]\.\d+\s+x\s+84[01-3]\.\d+\s+pts\s+\(A4\)",
        info, flags=re.MULTILINE
    ), "page size is not the required A4"
    assert not re.search(r"^Encrypted:\s+yes", info, flags=re.MULTILINE), (
        "produced PDF must not be encrypted"
    )

    # The final PDF must be self-contained on readers without TeX fonts.
    font_listing = command("pdffonts", str(pdf)).splitlines()[2:]
    assert font_listing, "pdffonts found no embedded book fonts"
    for line in font_listing:
        match = re.search(
            r"\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$",
            line
        )
        assert match, f"unrecognised pdffonts record: {line!r}"
        assert match.group(1) == "yes", (
            f"unembedded font in Chinese book PDF: {line}"
        )

    # Inspect the ACTUAL first PDF page, rather than trusting cover.tex alone.
    cover_text = command(
        "pdftotext", "-f", "1", "-l", "1", "-enc", "UTF-8",
        str(pdf), "-"
    )
    cover_flat = re.sub(r"\s+", "", cover_text)
    required_cover = ("应用代数", "密码学", "ArkadiiSlinko", "中文译本")
    missing_cover = [x for x in required_cover if x not in cover_flat]
    assert not missing_cover, (
        f"rendered first page lacks book-cover content: {missing_cover}"
    )

    extracted = command("pdftotext", "-enc", "UTF-8", "-layout", str(pdf), "-")
    clean = re.sub(r"\s+", "", extracted)
    essential = (
        "应用代数", "整数", "密码学", "群",
        "秘密共享", "汉明距离", "斯特林公式",
        "参考文献", "英汉对照术语索引", "中文版目录",
    )
    missing = [value for value in essential if value not in clean]
    assert not missing, f"missing major book sections in extracted PDF: {missing}"
    assert "\ufffd" not in clean, "replacement characters found in PDF text"

    last = max(1, pages - 20)
    backmatter = command(
        "pdftotext", "-f", str(last), "-l", str(pages),
        "-enc", "UTF-8", str(pdf), "-"
    )
    index = re.sub(r"\s+", "", backmatter)
    assert "英汉对照术语索引" in index, (
        "index missing from final 21 pages of the compiled book"
    )
    assert "并非中文版页码" in index, (
        "essential warning against using English-book page numbers missing"
    )
    assert all(
        value in index for value in ("汉明距离", "极小授权联盟", "Kraft")
    ), "end index appears incomplete"

    page_texts = extracted.split("\f")
    consecutive_empty = 0
    blank_runs = []
    for i, page in enumerate(page_texts[:pages], start=1):
        if len(re.sub(r"\s+", "", page)) < 10:
            consecutive_empty += 1
            if consecutive_empty == 3:
                blank_runs.append(f"{i-2}–{i}")
        else:
            consecutive_empty = 0
    assert not blank_runs, (
        f"three or more nearly empty consecutive pages: {blank_runs}"
    )

    log = pdf.with_suffix(".log")
    assert log.is_file(), (
        "full PDF publication check requires the corresponding XeLaTeX "
        "log, not only an independently supplied PDF"
    )
    overfull_hboxes = 0
    missing_chars = 0
    if log.is_file():
        log_text = log.read_text(encoding="utf-8", errors="replace")
        for severe in (
            "! LaTeX Error:", "! Undefined control sequence.",
            "! Emergency stop.", "! Missing $ inserted.",
        ):
            assert severe not in log_text, f"fatal TeX log diagnostic: {severe}"
        widths = [
            float(x) for x in re.findall(
                r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_text
            )
        ]
        overfull_hboxes = len(re.findall(r"Overfull \\hbox", log_text))
        assert all(width < 1.0 for width in widths), (
            "overfull hbox >= 1pt in final XeLaTeX log: "
            f"{sorted((x for x in widths if x >= 1.0), reverse=True)[:12]}"
        )
        missing_chars = len(
            re.findall(r"Missing character: There is no", log_text)
        )
        # latexmk must run sufficiently many passes to resolve TOC/links.
        unresolved = (
            r"There were undefined references",
            r"Rerun to get cross-references right",
            r"Label(s) may have changed. Rerun",
            r"undefined citations",
        )
        assert not any(warning in log_text for warning in unresolved), (
            "unresolved references/contents detected: rerun XeLaTeX "
            "until cross-references are stable"
        )
    assert missing_chars == 0, (
        f"{missing_chars} missing glyph diagnostics in XeLaTeX log"
    )

    print(
        "Slinko full PDF preflight PASS: "
        f"{pages} real A4 pages, {pdf.stat().st_size:,} bytes, "
        "Chinese chapters, bibliography and final bilingual index present. "
        f"Overfull hboxes requiring manual visual review: {overfull_hboxes}."
    )
    print(
        "NOTICE: postflight cannot independently certify every theorem, figure "
        "and page; complete source-to-PDF visual comparison remains separate."
    )


if __name__ == "__main__":
    main()
