#!/usr/bin/env python3
"""Publication preflight for the compiled Ron Gordon Chinese translation.

Usage: python3 scripts/check_pdf_preflight.py main.pdf [main.log]
Requires Poppler's pdfinfo, pdffonts, pdftotext (installed in GitHub Actions).
This tests *actual PDF output*, unlike source-only check_sources.py.
"""
from __future__ import annotations
import re
import subprocess
import sys
from pathlib import Path


def run(*args: str) -> str:
    proc = subprocess.run(args, check=False, capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(f"{' '.join(args)} failed:\n{proc.stderr[-1200:]}")
    return proc.stdout



def math_destinations(report: str) -> set[str]:
    """PDF named destinations of tagged math (both equation.* and AMS.*).

    AMS may also include auxiliary anchors, so counts are a smoke-test,
    not a bijection between printed tags and PDF destinations.
    """
    names = re.findall(
        r'(?m)^\s*\d+\s+\[.*?\]\s+"([^"]+)"\s*    errors: list[str] = []
    if len(sys.argv) not in (2, 3):
        print("Usage: check_pdf_preflight.py book.pdf [book.log]", file=sys.stderr)
        return 2
    pdf = Path(sys.argv[1])
    log = Path(sys.argv[2]) if len(sys.argv) == 3 else pdf.with_suffix(".log")
    if not pdf.is_file() or pdf.stat().st_size < 20_000:
        print(f"FAIL: no substantial compiled PDF at {pdf}", file=sys.stderr)
        return 1

    info = run("pdfinfo", str(pdf))
    page_match = re.search(r"(?m)^Pages:\s*(\d+)\s*$", info)
    size_match = re.search(r"(?m)^Page size:\s*(.+)$", info)
    pages = int(page_match.group(1)) if page_match else 0
    size = size_match.group(1).strip() if size_match else "UNKNOWN"
    if pages < 70:
        errors.append(f"full-book PDF too short: {pages} pages")
    if "A4" not in size:
        errors.append(f"incorrect paper size (expected A4): {size}")

    # Manual source numbering uses amsmath \\tag on 949 formulas.  A PDF may
    # look correct yet silently collapse all equation hyperlinks to one
    # destination per chapter.  Verify the actual PDF named destinations.
    destinations = run("pdfinfo", "-dests", str(pdf))
    # amsmath uses different anchor namespaces for tagged displays.
    # equation yields equation.<chapter>.<counter>; align with manual \tag
    # yields AMS.<counter>. The old equation-only test missed valid links.
    equation_destinations = math_destinations(destinations)
    numbered_eq = sum(name.startswith("equation.") for name in equation_destinations)
    numbered_ams = sum(name.startswith("AMS.") for name in equation_destinations)
    if len(equation_destinations) < 900:
        errors.append(
            "collapsed or missing math hyperlink destinations: "
            f"{len(equation_destinations)} unique "
            f"({numbered_eq} equation.*, {numbered_ams} AMS.*; expected at least 900)"
        )

    font_report = run("pdffonts", str(pdf))
    # Poppler lines end with columns: emb, sub, uni, object ID, generation.
    font_lines = font_report.splitlines()[2:]
    embedded = 0
    for line in font_lines:
        values = re.search(r"\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", line)
        if values:
            if values.group(1) != "yes":
                errors.append(f"non-embedded PDF font: {line.strip()}")
            else:
                embedded += 1
    if embedded == 0:
        errors.append("no embedded fonts recognized by pdffonts")

    extracted = run("pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-")
    compact = re.sub(r"\s+", "", extracted)
    for section in ("目录", "后记", "渐近方法", "积分变换", "柯西主值"):
        if section not in compact:
            errors.append(f"required book section not found in PDF text: {section}")
    if "\ufffd" in extracted:
        errors.append("replacement character U+FFFD in extracted PDF text")

    if not log.is_file():
        errors.append(f"missing final XeLaTeX build log: {log}")
    else:
        report = log.read_text(encoding="utf-8", errors="replace")
        for label, pattern in (
            ("missing glyph", r"(?m)^Missing character:"),
            ("undefined reference", r"(?m)(?:LaTeX Warning: Reference .* undefined|There were undefined references)"),
            ("overfull box", r"(?m)^Overfull \\[hv]box"),
            ("LaTeX error", r"(?m)^! (?:LaTeX|Package|Undefined control sequence)"),
            ("unsettled cross reference", r"Rerun to get cross-references right"),
        ):
            matches = re.findall(pattern, report)
            if matches:
                errors.append(f"{label}: {len(matches)} occurrence(s)")

    print(f"Publication PDF preflight: {pages} pages; {size}; {embedded} embedded font records; {len(equation_destinations)} unique math destinations ({numbered_eq} equation.*, {numbered_ams} AMS.*)")
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print("PASS: PDF format, sections, font embedding, glyphs, layout and references")
    print("Note: passing this automatic preflight does NOT replace manual page-by-page visual proofing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
,
        report,
    )
    return {
        name for name in names
        if re.fullmatch(r"equation\.(?:\d+\.)*\d+|AMS\.\d+", name)
    }


def main() -> int:
    errors: list[str] = []
    if len(sys.argv) not in (2, 3):
        print("Usage: check_pdf_preflight.py book.pdf [book.log]", file=sys.stderr)
        return 2
    pdf = Path(sys.argv[1])
    log = Path(sys.argv[2]) if len(sys.argv) == 3 else pdf.with_suffix(".log")
    if not pdf.is_file() or pdf.stat().st_size < 20_000:
        print(f"FAIL: no substantial compiled PDF at {pdf}", file=sys.stderr)
        return 1

    info = run("pdfinfo", str(pdf))
    page_match = re.search(r"(?m)^Pages:\s*(\d+)\s*$", info)
    size_match = re.search(r"(?m)^Page size:\s*(.+)$", info)
    pages = int(page_match.group(1)) if page_match else 0
    size = size_match.group(1).strip() if size_match else "UNKNOWN"
    if pages < 70:
        errors.append(f"full-book PDF too short: {pages} pages")
    if "A4" not in size:
        errors.append(f"incorrect paper size (expected A4): {size}")

    # Manual source numbering uses amsmath \\tag on 949 formulas.  A PDF may
    # look correct yet silently collapse all equation hyperlinks to one
    # destination per chapter.  Verify the actual PDF named destinations.
    destinations = run("pdfinfo", "-dests", str(pdf))
    # amsmath uses different anchor namespaces for tagged displays.
    # equation yields equation.<chapter>.<counter>; align with manual \tag
    # yields AMS.<counter>. The old equation-only test missed valid links.
    equation_destinations = math_destinations(destinations)
    numbered_eq = sum(name.startswith("equation.") for name in equation_destinations)
    numbered_ams = sum(name.startswith("AMS.") for name in equation_destinations)
    if len(equation_destinations) < 900:
        errors.append(
            "collapsed or missing math hyperlink destinations: "
            f"{len(equation_destinations)} unique "
            f"({numbered_eq} equation.*, {numbered_ams} AMS.*; expected at least 900)"
        )

    font_report = run("pdffonts", str(pdf))
    # Poppler lines end with columns: emb, sub, uni, object ID, generation.
    font_lines = font_report.splitlines()[2:]
    embedded = 0
    for line in font_lines:
        values = re.search(r"\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", line)
        if values:
            if values.group(1) != "yes":
                errors.append(f"non-embedded PDF font: {line.strip()}")
            else:
                embedded += 1
    if embedded == 0:
        errors.append("no embedded fonts recognized by pdffonts")

    extracted = run("pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-")
    compact = re.sub(r"\s+", "", extracted)
    for section in ("目录", "后记", "渐近方法", "积分变换", "柯西主值"):
        if section not in compact:
            errors.append(f"required book section not found in PDF text: {section}")
    if "\ufffd" in extracted:
        errors.append("replacement character U+FFFD in extracted PDF text")

    if not log.is_file():
        errors.append(f"missing final XeLaTeX build log: {log}")
    else:
        report = log.read_text(encoding="utf-8", errors="replace")
        for label, pattern in (
            ("missing glyph", r"(?m)^Missing character:"),
            ("undefined reference", r"(?m)(?:LaTeX Warning: Reference .* undefined|There were undefined references)"),
            ("overfull box", r"(?m)^Overfull \\[hv]box"),
            ("LaTeX error", r"(?m)^! (?:LaTeX|Package|Undefined control sequence)"),
            ("unsettled cross reference", r"Rerun to get cross-references right"),
        ):
            matches = re.findall(pattern, report)
            if matches:
                errors.append(f"{label}: {len(matches)} occurrence(s)")

    print(f"Publication PDF preflight: {pages} pages; {size}; {embedded} embedded font records; {len(equation_destinations)} unique math destinations ({numbered_eq} equation.*, {numbered_ams} AMS.*)")
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print("PASS: PDF format, sections, font embedding, glyphs, layout and references")
    print("Note: passing this automatic preflight does NOT replace manual page-by-page visual proofing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
