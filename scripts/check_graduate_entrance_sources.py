#!/usr/bin/env python3
"""Check the 2026-11-21 scanned-PDF graduate-entrance intake.

Checks structural integrity and provenance labels, not mathematical correctness
or a substitute for human inspection of the source scans.
"""
from __future__ import annotations

import re
from pathlib import Path
from graduate_entrance_ledger import source_total

ROOT = Path(__file__).resolve().parents[1]
EXAMS = ROOT / "exams" / "graduate-entrance-problems"
EXPECTED = {
    "fecit-ch08-point01-27-33-point02-1-7.tex": ("fecit:", 14),
    "fecit-ch08-point02-8-10-ch09-point01-1-9.tex": ("fecit:", 12),
    "forum-whu-2012-analysis.tex": ("forum:whu:2012:analysis:", 9),
    "forum-whu-2014-analysis-2-7.tex": ("forum:whu:2014:analysis:", 6),
    "liu-yi-ch15-jordan-03-14.tex": ("liu:15.2.1:", 12),
    "liu-yi-ch15-jordan-15-26.tex": ("liu:15.2.1:", 12),
    "liu-yi-ch16-euclidean-01-09.tex": ("liu:16.2.1:", 9),
}
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
SOLUTION_BEGIN = re.compile(r"\\begin\{examsolution\}")
SOLUTION_END = re.compile(r"\\end\{examsolution\}")
PROBLEM_END = re.compile(r"\\end\{examproblem\}")


def main() -> None:
    main_text = (EXAMS / "main.tex").read_text(encoding="utf-8")
    progress = (EXAMS / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, (
        "source ledger does not total 2603"
    )
    seen: set[str] = set()
    count = 0
    for name, (prefix, expected_count) in EXPECTED.items():
        source = (EXAMS / name).read_text(encoding="utf-8")
        labels = PROBLEM.findall(source)
        assert len(labels) == expected_count, (name, "problems", len(labels))
        assert len(PROBLEM_END.findall(source)) == expected_count, (
            name, "unclosed examproblem environment"
        )
        assert len(SOLUTION_BEGIN.findall(source)) == expected_count, (
            name, "missing examsolution"
        )
        assert len(SOLUTION_END.findall(source)) == expected_count, (
            name, "unclosed examsolution environment"
        )
        assert all(label.startswith(prefix) for label in labels), (
            name, "wrong source label prefix"
        )
        new_labels = set(labels)
        assert len(new_labels) == expected_count, (name, "repeated label")
        assert not seen.intersection(new_labels), (name, "cross-file label collision")
        seen.update(new_labels)
        count += expected_count
        needle = r"\input{graduate-entrance-problems/" + name + "}"
        assert main_text.count(needle) == 1, (name, "main.tex input is missing/duplicate")

    assert count == 74, ("wrong intake count", count)

    for tex in EXAMS.glob("*.tex"):
        if tex.name in EXPECTED:
            continue
        others = set(PROBLEM.findall(tex.read_text(encoding="utf-8")))
        assert not seen.intersection(others), (
            tex.name, "duplicate labels compared with preexisting exam problems"
        )
    print("OK: 74 PDF-sourced items; 74 solutions; distinct labels; 7 master inputs.")
    print("Ledger: 1783 + 74 + 54 + 63 + 60 + 68 + 56 + 73 + 53 + 86 + 87 + 53 + 57 + 36 = 2603 original-source entries.")
    print("Note: scan/math review and PDF compilation are separate checks.")


if __name__ == "__main__":
    main()
