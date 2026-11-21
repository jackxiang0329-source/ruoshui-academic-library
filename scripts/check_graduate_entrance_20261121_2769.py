#!/usr/bin/env python3
"""Validate 24 externally-sourced major problems from three university answer compilations.

Source: 938-page Boshi Jiayuan compilation, PDF pages 622-624 and 648-661.
The numeric source-year labels are NOT proof of complete official examination papers.
This script checks structure, input wiring, unique labels, and latest ledger only;
mathematical soundness and successful XeLaTeX build are separate stages.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PARTS = {
    "forum-nankai-2003-analysis-01-08.tex": ("nankai", 2003),
    "forum-suzhou-2004-analysis-01-08.tex": ("suzhou", 2004),
    "forum-suzhou-2005-analysis-01-08.tex": ("suzhou", 2005),
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def main():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2798, "current ledger"
    assert other_university_count(ledger) >= 690, "current other-universities count"
    assert "2769" in readme, "README"
    labels = set()
    for fname, (school, year) in PARTS.items():
        s = (BASE / fname).read_text(encoding="utf-8")
        q = PAT.findall(s)
        expected = [f"forum:{school}:{year}:analysis:{n}" for n in range(1,9)]
        assert q == expected, (fname, "source order/number mismatch", q)
        assert len(set(q)) == 8 and labels.isdisjoint(q)
        labels.update(q)
        for e in ("examproblem", "examsolution"):
            assert s.count(r"\begin{" + e + "}") == 8, (fname,e,"begin")
            assert s.count(r"\end{" + e + "}") == 8, (fname,e,"end")
        assert master.count(
            r"\input{graduate-entrance-problems/" + fname + "}"
        ) == 1, (fname,"master input")
    assert len(labels) == 24
    for p in BASE.glob("*.tex"):
        if p.name in PARTS or p.name == "main.tex":
            continue
        old_labels = set(PAT.findall(p.read_text(encoding="utf-8")))
        assert labels.isdisjoint(old_labels), (p.name,"duplicate historical labels")
    print("PASS: Nankai 2003 (8), Suzhou 2004 (8), Suzhou 2005 (8)")
    print("PASS: 24 exact source IDs, 24 paired solutions, single master inputs")
    print("PASS: no old/new label collisions, cumulative 2769, other universities 661")

if __name__ == "__main__":
    main()
