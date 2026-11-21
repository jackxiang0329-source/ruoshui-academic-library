#!/usr/bin/env python3
"""Validate 2026-11-21 latest PDF-based intake (63 original-source questions).

Structural, reference-label, and compilation-input checks only.
Does not assert that a solution is mathematically correct or that the source
scan is free of ambiguities.
"""
from __future__ import annotations

import re
from pathlib import Path
from graduate_entrance_ledger import source_total

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
EXPECTED = {
    "fecit-ch09-point03-05-13.tex": ("fecit:9-3-", 9),
    "fecit-ch09-point03-14-26.tex": ("fecit:9-3-", 13),
    "fecit-ch10-point01-01-08.tex": ("fecit:10-1-", 8),
    "fecit-ch10-point01-09-17.tex": ("fecit:10-1-", 9),
    "fecit-ch10-point01-18-29.tex": ("fecit:10-1-", 12),
    "liu-yi-ch16-bilinear-23-and-01-06.tex": ("liu:16.2.", 7),
    "forum-whu-2015-analysis-verified-except-ii.tex": ("forum:whu:2015:analysis:", 5),
}
START = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
SSTART = re.compile(r"\\begin\{examsolution\}")
PEND = re.compile(r"\\end\{examproblem\}")
SEND = re.compile(r"\\end\{examsolution\}")


def run() -> None:
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, (
        "latest ledger not reconciled to 2603"
    )
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    labels: set[str] = set()
    count = 0
    for name, (prefix, expected) in EXPECTED.items():
        body = (BASE / name).read_text(encoding="utf-8")
        ids = START.findall(body)
        assert len(ids) == expected, (name, "problem count", len(ids))
        assert len(PEND.findall(body)) == expected, (name, "unmatched problems")
        assert len(SSTART.findall(body)) == expected, (name, "missing solutions")
        assert len(SEND.findall(body)) == expected, (name, "unmatched solutions")
        assert all(x.startswith(prefix) for x in ids), (name, "source label prefix")
        assert not labels.intersection(ids), (name, "duplicate labels across new files")
        assert len(set(ids)) == expected, (name, "duplicated within file")
        labels.update(ids)
        count += expected
        needle = r"\input{graduate-entrance-problems/" + name + "}"
        assert master.count(needle) == 1, (name, "main.tex missing or duplicate input")

    assert count == 63 and len(labels) == 63
    # Check collisions with all existing, including former 74-source intake and original extras.
    for path in BASE.glob("*.tex"):
        if path.name in EXPECTED:
            continue
        other_ids = set(START.findall(path.read_text(encoding="utf-8")))
        assert not labels.intersection(other_ids), (path.name, "existing label collision")

    assert "forum:whu:2015:analysis:2" not in labels, (
        "the malformed 2015 paper II must remain uncounted pending a legible alternate source"
    )
    print("OK: 63 source-located problems, 63 solutions, 7 source files, unique labels.")
    print("Ledger: 1911 + 63 + 60 + 68 + 56 + 73 + 53 + 86 + 87 + 53 + 57 + 36 = 2603 original-source entries.")
    print("Structural checks do not replace mathematical/source review or XeLaTeX build.")


if __name__ == "__main__":
    run()
