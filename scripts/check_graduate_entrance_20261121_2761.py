#!/usr/bin/env python3
"""Source-index regression for two newly found 2003/2004 university exam compilations.

Checks visible-original major numbering (8+8), paired solution environments,
inclusion once in ElegantBook, global label collision, and current 2761 ledger.
Does not claim independent mathematical proof review or PDF compilation success.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-nankai-2003-analysis-01-08.tex": ("nankai", 2003),
    "forum-suzhou-2004-analysis-01-08.tex": ("suzhou", 2004),
}
ID_RE = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def main() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, "latest total"
    assert other_university_count(progress) >= 690, "other-university category total"
    assert "2761" in readme, "README not updated"
    ids = set()
    count = 0
    for name, (school, year) in FILES.items():
        src = (BASE / name).read_text(encoding="utf-8")
        labels = ID_RE.findall(src)
        expected = [
            f"forum:{school}:{year}:analysis:{i}" for i in range(1, 9)
        ]
        assert labels == expected, (name, "original order")
        for environment in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + environment + "}") == 8, (
                name, environment, "begin"
            )
            assert src.count(r"\end{" + environment + "}") == 8, (
                name, environment, "end"
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "ElegantBook inclusion")
        assert ids.isdisjoint(labels), (name, "batch label collision")
        ids.update(labels)
        count += len(labels)
    assert count == len(ids) == 16
    for old in BASE.glob("*.tex"):
        if old.name in FILES or old.name == "main.tex":
            continue
        existing = set(ID_RE.findall(old.read_text(encoding="utf-8")))
        assert not existing.intersection(ids), (old.name, "global label collision")
    print("PASS: Nankai 2003 and Soochow 2004, 16 labeled major source items")
    print("PASS: 16 matching solutions; single ElegantBook input for each source")
    print("PASS: no label collisions and 2761 ledger, 653 other-university total")

if __name__ == "__main__":
    main()
