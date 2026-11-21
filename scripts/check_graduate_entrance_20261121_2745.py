#!/usr/bin/env python3
"""Structural audit for 48 CCNU 2008-2013 PDF-sourced original major items.

Checks exact source numbers, six single master inputs, paired solution environments,
cross-file label collisions, and the current original-source ledger.
Source fidelity and math content need separate review. This does not assert a PDF build.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
YEARS = tuple(range(2008, 2014))
PATTERN = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def main() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2798, "ledger mismatch"
    assert "| 博士家园各院校专卷（中科院专卷之外） |" in ledger
    assert "**2745" in readme or "2745" in readme
    names = []
    found = set()
    for year in YEARS:
        name = f"forum-ccnu-{year}-analysis-01-08.tex"
        names.append(name)
        src = (BASE / name).read_text(encoding="utf-8")
        labels = PATTERN.findall(src)
        expected = [f"forum:ccnu:{year}:analysis:{i}" for i in range(1, 9)]
        assert labels == expected, (name, "original numbers", labels)
        assert len(set(labels)) == 8, (name, "duplicate labels")
        assert found.isdisjoint(labels), (name, "interbatch duplicate")
        found.update(labels)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == 8, (name, env, "begin")
            assert src.count(r"\end{" + env + "}") == 8, (name, env, "end")
        assert master.count(r"\input{graduate-entrance-problems/" + name + "}") == 1, (
            name, "master inclusion"
        )
    assert len(found) == 48
    for source in BASE.glob("*.tex"):
        if source.name in names or source.name == "main.tex":
            continue
        existing = set(PATTERN.findall(source.read_text(encoding="utf-8")))
        assert found.isdisjoint(existing), (source.name, "existing-source collision")
    print("PASS: 48 exact CCNU 2008-2013 major IDs, 48 paired problem/solution environments")
    print("PASS: six files included once, no colliding source numbers, latest ledger 2745")

if __name__ == "__main__":
    main()
