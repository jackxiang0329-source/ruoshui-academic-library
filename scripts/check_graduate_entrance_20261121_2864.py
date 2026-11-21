#!/usr/bin/env python3
"""Source-index QA for 24 Boshi Jiayuan secondary-source university problems.

Pages 624--626, 661--668 and 772--775 of a user supplied 938-page PDF.
DLUT answer-only pages have NO YEAR, and partial answer-only prompts are
not authenticated full official exam texts; this audit proves structure only.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PARTS = {
    "forum-zjnu-2005-analysis-01-07.tex": [
        f"forum:zjnu:2005:analysis:{i}" for i in range(1, 8)
    ],
    "forum-nankai-2004-analysis-partial-01-02-03-04-06-08.tex": [
        f"forum:nankai:2004:analysis:{i}" for i in (1,2,3,4,6,8)
    ],
    "forum-dlut-undated-analysis-partial-01-05-07-09-13.tex": [
        f"forum:dlut:undated:analysis:{i}" for i in (1,2,3,4,5,7,9,10,11,12,13)
    ],
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2864, "source ledger"
    assert other_university_count(progress) >= 756, "other-university ledger"
    assert "2864" in readme, "README total not refreshed"
    labels = set()
    for name, expected in PARTS.items():
        src = (BASE / name).read_text(encoding="utf-8")
        actual = PAT.findall(src)
        assert actual == expected, (name, "original-source number/order", actual)
        assert labels.isdisjoint(actual), (name, "duplicate batch labels")
        labels.update(actual)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (
                name, "unpaired start", env
            )
            assert src.count(r"\end{" + env + "}") == len(expected), (
                name, "unpaired end", env
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "missing or duplicated master input")
    assert len(labels) == 24
    for old in BASE.glob("*.tex"):
        if old.name in PARTS or old.name == "main.tex":
            continue
        old_ids = set(PAT.findall(old.read_text(encoding="utf-8")))
        assert labels.isdisjoint(old_ids), (old.name, "historical label collision")
    assert "forum:dlut:undated:analysis:14" not in labels
    assert "forum:nankai:2004:analysis:5" not in labels
    print("PASS: Zhejiang Normal 2005 seven, Nankai 2004 six, undated DLUT eleven")
    print("PASS: 24 distinct original/secondary source numbers and paired solutions")
    print("PASS: three single ElegantBook inputs; no historical label collisions")
    print("PASS: incomplete items excluded; 2864 current ledger, 756 other universities")

if __name__ == "__main__":
    check()
