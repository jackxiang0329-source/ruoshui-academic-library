#!/usr/bin/env python3
"""Latest 34-question source structure audit for four university exam compilations.

These are SOURCE MAJOR labels, not subquestion inflation. Some source pages
are secondary answer-only collections, NOT official exam text verification.
Checks paired answer environments, exact primary source numbering, unique
ElegantBook inclusion, historical ID noncollision and rolling ledger 2874.
Does not certify mathematical peer review or XeLaTeX/PDF build.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PARTS = {
    "forum-zjnu-2005-analysis-01-07.tex":
        [f"forum:zjnu:2005:analysis:{i}" for i in range(1,8)],
    "forum-nankai-2004-analysis-partial-01-02-03-04-06-08.tex":
        [f"forum:nankai:2004:analysis:{i}" for i in (1,2,3,4,6,8)],
    "forum-dlut-undated-analysis-partial-01-05-07-09-13.tex":
        [f"forum:dlut:undated:analysis:{i}" for i in (1,2,3,4,5,7,9,10,11,12,13)],
    "forum-sjtu-2004-analysis-01-10.tex":
        [f"forum:sjtu:2004:analysis:{i}" for i in range(1,11)],
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2874, "current total"
    assert other_university_count(progress) >= 766, "other-university source count"
    assert "2874" in readme, "README total"
    labels = set()
    for name, expected in PARTS.items():
        src = (BASE / name).read_text(encoding="utf-8")
        actual = PAT.findall(src)
        assert actual == expected, (name, "source numbering", actual)
        assert labels.isdisjoint(actual), (name, "batch duplicate")
        labels.update(actual)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (
                name, "mismatch begin", env
            )
            assert src.count(r"\end{" + env + "}") == len(expected), (
                name, "mismatch end", env
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "master input count")
    assert len(labels) == 34
    for other in BASE.glob("*.tex"):
        if other.name in PARTS or other.name == "main.tex":
            continue
        old = set(PAT.findall(other.read_text(encoding="utf-8")))
        assert labels.isdisjoint(old), (other.name, "historical ID collision")
    assert "forum:dlut:undated:analysis:14" not in labels
    assert "forum:nankai:2004:analysis:5" not in labels
    print("PASS four university source batches (7+6+11+10 = 34)")
    print("PASS 34 uniquely labeled major items, 34 paired solutions")
    print("PASS four exact ElegantBook inputs, no old/new duplicate source labels")
    print("PASS unverified majors excluded, 2874 cumulative, other universities 766")

if __name__ == "__main__":
    check()
