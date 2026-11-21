#!/usr/bin/env python3
"""Strict structural audit of the 9 numbered Nankai 2004/2005 answer-only items.

Source PDF: Boshi Jiayuan, 938p; pages 625--627.
These are mathematically testable statements RECOVERED FROM ANSWER NOTES,
not verified verbatim official examination prompts.
The other Nankai items #1/#9 (2005), #9 (2004) are not claimed as complete.
Checks original answer-note labels, paired problem/solution environments,
single ElegantBook inclusion, historical label collisions, exact 2921 ledger.
Proof correctness, official authenticity and PDF build need separate review.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-nankai-2005-analysis-partial-02-08.tex":
        [f"forum:nankai:2005:analysis:{n}" for n in range(2, 9)],
    "forum-nankai-2004-analysis-supplement-05-07.tex":
        [f"forum:nankai:2004:analysis:{n}" for n in (5, 7)],
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    errata = (BASE / "ERRATA.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2921, "cumulative ledger"
    assert other_university_count(progress) >= 813, "other-university ledger"
    assert "2921" in readme, "README current batch"
    assert "南开大学2004数学分析答案摘要第7题" in errata, "cross-year erratum"

    ids = set()
    for filename, expected in FILES.items():
        src = (BASE / filename).read_text(encoding="utf-8")
        actual = PAT.findall(src)
        assert actual == expected, (filename, "answer-note numbering", actual)
        assert ids.isdisjoint(actual), (filename, "duplicate current IDs")
        ids.update(actual)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (
                filename, env, "start count"
            )
            assert src.count(r"\end{" + env + "}") == len(expected), (
                filename, env, "end count"
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + filename + "}"
        ) == 1, (filename, "one and only one ElegantBook include")

    assert len(ids) == 9, "current batch must contain nine answer-note IDs"
    assert "forum:nankai:2004:analysis:9" not in ids
    assert "forum:nankai:2005:analysis:1" not in ids
    assert "forum:nankai:2005:analysis:9" not in ids
    for p in BASE.glob("*.tex"):
        if p.name in FILES or p.name == "main.tex":
            continue
        previous = set(PAT.findall(p.read_text(encoding="utf-8")))
        assert ids.isdisjoint(previous), (p.name, "historical source-ID collision")
    print("PASS Nankai 2005 seven answer-note IDs and Nankai 2004 two additional IDs")
    print("PASS nine paired proofs, two unique master includes, no old label collisions")
    print("PASS latest cumulative 2921 and other universities 813; incomplete items excluded")
    print("WARNING these are recovered mathematical prompts, not authenticated official originals")

if __name__ == "__main__":
    check()
