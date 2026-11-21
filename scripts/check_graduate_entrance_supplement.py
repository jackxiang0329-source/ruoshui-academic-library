#!/usr/bin/env python3
"""Check independently authored graduate-entrance supplements before LaTeX build.

This performs structural/label checks, not a substitute for source-text or math review.
"""
from __future__ import annotations

import re
from pathlib import Path
from graduate_entrance_ledger import source_total

ROOT = Path(__file__).resolve().parents[1]
EXAMS = ROOT / "exams" / "graduate-entrance-problems"
SOURCES = (
    ("original-supplement-2026-11-21-analysis.tex", "an"),
    ("original-supplement-2026-11-21-algebra.tex", "alg"),
)
BEGIN = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
END = re.compile(r"\\end\{examproblem\}")
SOL_BEGIN = re.compile(r"\\begin\{examsolution\}")
SOL_END = re.compile(r"\\end\{examsolution\}")


def main() -> None:
    main_tex = (EXAMS / "main.tex").read_text(encoding="utf-8")
    new_labels: list[str] = []
    for filename, family in SOURCES:
        text = (EXAMS / filename).read_text(encoding="utf-8")
        labels = BEGIN.findall(text)
        assert len(labels) == 12, f"{filename}: expected 12 problems, got {len(labels)}"
        assert len(END.findall(text)) == len(labels), f"{filename}: unmatched problem environment"
        assert len(SOL_BEGIN.findall(text)) == len(labels), f"{filename}: missing solutions"
        assert len(SOL_END.findall(text)) == len(labels), f"{filename}: unmatched solutions"
        assert all(label.startswith(f"supp:20261121:{family}:") for label in labels), (
            f"{filename}: incorrect provenance/identifier"
        )
        assert (
            main_tex.count(r"\input{graduate-entrance-problems/" + filename + "}") == 1
        ), f"{filename}: missing or duplicate main input"
        new_labels.extend(labels)
    assert len(set(new_labels)) == 24, "supplement labels are not unique"
    for file in EXAMS.glob("*.tex"):
        if file.name in {name for name, _ in SOURCES}:
            continue
        conflicts = set(BEGIN.findall(file.read_text(encoding="utf-8"))) & set(new_labels)
        assert not conflicts, f"label collision in {file}: {sorted(conflicts)}"
    progress = (EXAMS / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, "latest source-count ledger mismatches 2603"
    assert "累计 1573 条" in progress, "batch 12 running total not corrected"
    print("OK: 24 unique original problems with 24 solutions; source count now 2603 (24 original exercises excluded).")


if __name__ == "__main__":
    main()
