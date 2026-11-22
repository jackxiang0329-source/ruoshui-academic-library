#!/usr/bin/env python3
"""Current-state graduate entrance QA; replaces dated, cumulative snapshot checks.

Tests:
  * each source file included once by main.tex
  * examproblem/examsolution environment counts are paired
  * source labels are unique across the included source files
  * all 15 Boshi physical-page batches appear in the source ledger
  * scan-image recovery of ZJU 2007 analysis #1..#8 is retained

This is a structural/source index check, NOT a proof of mathematical
correctness, official exam provenance, nor successful PDF compilation.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXAMS = ROOT / "exams" / "graduate-entrance-problems"
DOCS = ROOT / "docs"
MAIN = EXAMS / "main.tex"
INPUT = re.compile(r"\\input\{graduate-entrance-problems/([^}]+\.tex)\}")
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
BATCHES = [
    (2, 64, 126), (3, 127, 189), (4, 190, 252),
    (5, 253, 315), (6, 316, 378), (7, 379, 441),
    (8, 442, 504), (9, 505, 567), (10, 568, 630),
    (11, 631, 693), (12, 694, 756), (13, 757, 819),
    (14, 820, 882), (15, 883, 938),
]


def check_exams() -> tuple[int, int]:
    text = MAIN.read_text(encoding="utf-8")
    inputs = INPUT.findall(text)
    duplicates = [p for p, count in Counter(inputs).items() if count != 1]
    assert not duplicates, f"duplicate main.tex inputs: {duplicates}"
    assert len(inputs) >= 300, f"unexpectedly few input source files: {len(inputs)}"
    all_labels: dict[str, str] = {}
    orphan_files = set(f.name for f in EXAMS.glob("*.tex")) - set(inputs) - {"main.tex"}
    count_files = 0
    for name in inputs:
        path = EXAMS / name
        assert path.is_file(), f"missing \\input target: {name}"
        data = path.read_text(encoding="utf-8")
        labels = PROBLEM.findall(data)
        for env in ("examproblem", "examsolution"):
            b = data.count(r"\begin{" + env + "}")
            e = data.count(r"\end{" + env + "}")
            assert b == e == len(labels), (name, env, "begin/end or solution mismatch", b, e, len(labels))
        for label in labels:
            assert label not in all_labels, f"source ID {label!r} duplicated in {name} and {all_labels[label]}"
            all_labels[label] = name
        count_files += 1
    assert len(all_labels) >= 2900, f"unexpectedly few source items: {len(all_labels)}"
    for name in sorted(orphan_files):
        print(f"WARN: unreferenced standalone TeX file (retained): {name}")
    print(f"PASS: {count_files} unique included TeX files and {len(all_labels)} distinct question/solution pairs")
    return len(inputs), len(all_labels)


def check_boshi_source_ledger() -> None:
    ledger = (DOCS / "BOSHI_15_PASS_SOURCE_LEDGER.md").read_text(encoding="utf-8")
    bundle = (DOCS / "BOSHI_PAGE_AUDITS.md").read_text(encoding="utf-8")
    assert "| 1/15 | 1–63 |" in ledger
    assert "3003" in ledger and "1044" in ledger
    count = 63
    for batch, first, last in BATCHES:
        filename = f"BOSHI_BATCH{batch:02d}_{first:03d}_{last:03d}_PAGE_AUDIT.md"
        begin = f"<!-- BOSHI_AUDIT_START:{filename} -->"
        end = f"<!-- BOSHI_AUDIT_END:{filename} -->"
        assert bundle.count(begin) == bundle.count(end) == 1, filename
        report = bundle.split(begin, 1)[1].split(end, 1)[0]
        assert f"| {batch}/15 | {first}–{last} |" in ledger
        missing = [p for p in range(first, last + 1)
                   if not re.search(rf"^\\| {p} \\|", report, re.M)]
        assert not missing, (filename, missing[:6])
        count += last - first + 1
    assert count == 938, count
    print("PASS: Boshi all 15 source-indexed batches cover PDF pages 1..938")



def check_zju_2007_recovery() -> None:
    main = MAIN.read_text(encoding="utf-8")
    for filename, start, stop in [
        ("forum-zju-2007-analysis-01-04.tex", 1, 5),
        ("forum-zju-2007-analysis-05-08.tex", 5, 9),
    ]:
        data = (EXAMS / filename).read_text(encoding="utf-8")
        found = PROBLEM.findall(data)
        assert found == [f"forum:zju:2007:analysis:{i}" for i in range(start, stop)], filename
        assert main.count(r"\input{graduate-entrance-problems/" + filename + "}") == 1
        assert any(mark in data for mark in ("第三方", "非官方", "不是已认证", "个人题解")), filename
    print("PASS: ZJU 2007 8 major questions retain third-party-source distinction")


if __name__ == "__main__":
    check_exams()
    check_boshi_source_ledger()
    check_zju_2007_recovery()
    print("PASS: structural checks completed; mathematics and PDF build require separate review")
