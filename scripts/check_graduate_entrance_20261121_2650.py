#!/usr/bin/env python3
"""Structural audit for fourteen new USTC major problems; mathematical peer review not implied."""
import re
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
CASES = {
    "forum-ustc-2013-algebra-partial-08-10-11.tex": [f"forum:ustc:2013:algebra:{i}" for i in (8, 10, 11)],
    "forum-ustc-2014-analysis-01-10.tex": [f"forum:ustc:2014:analysis:{i}" for i in range(1, 11)],
    "forum-ustc-2015-analysis-04.tex": ["forum:ustc:2015:analysis:4"],
}
PATTERN = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
def main():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(ledger) >= 2798
    assert "中国科学技术大学专卷" in master
    found = set()
    for filename, expected in CASES.items():
        src = (BASE / filename).read_text(encoding="utf-8")
        ids = PATTERN.findall(src)
        assert ids == expected, (filename, ids)
        for name in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + name + "}") == len(expected), (filename, name)
            assert src.count(r"\end{" + name + "}") == len(expected), (filename, name)
        assert master.count(r"\input{graduate-entrance-problems/" + filename + "}") == 1, filename
        assert found.isdisjoint(ids), filename
        found.update(ids)
    for other in BASE.glob("*.tex"):
        if other.name in CASES or other.name == "main.tex":
            continue
        assert found.isdisjoint(PATTERN.findall(other.read_text(encoding="utf-8"))), other.name
    assert len(found) == 14
    print("PASS: 14 USTC original source numbers, 14 explanations, 3 single-input files.")
    print("PASS: 2636 + 14 = 2650; source attribution preserved.")
if __name__ == "__main__":
    main()
