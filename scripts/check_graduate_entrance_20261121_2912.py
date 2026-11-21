#!/usr/bin/env python3
"""Strict structural QA for 28 university mathematics-analysis source majors.

Source: user-supplied Boshi Jiayuan 938p PDF, pages 726--729 & 737--743.
ECNU 2004 major 1 and BUAA 2004 majors 3/4/6 are intentionally excluded
due to damage or ambiguity. This checks source labels, paired solutions,
single ElegantBook master input, collisions against other indexed TeX
and the current 2912/804 ledger. It does NOT prove mathematical correctness,
official-exam authenticity or successful XeLaTeX compilation.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-ecnu-2000-analysis-01-06.tex":
        [f"forum:ecnu:2000:analysis:{i}" for i in range(1,7)],
    "forum-ecnu-2001-analysis-01-06.tex":
        [f"forum:ecnu:2001:analysis:{i}" for i in range(1,7)],
    "forum-ecnu-2004-analysis-partial-02-08.tex":
        [f"forum:ecnu:2004:analysis:{i}" for i in range(2,9)],
    "forum-thu-2000-analysis-01-05.tex":
        [f"forum:thu:2000:analysis:{i}" for i in range(1,6)],
    "forum-buaa-2004-analysis-partial-01-02-05-07.tex":
        [f"forum:buaa:2004:analysis:{i}" for i in (1,2,5,7)],
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2912, "current ledger"
    assert other_university_count(progress) >= 804, "other-university source row"
    assert "2912" in readme, "README current version"
    ids = set()
    for name, expected in FILES.items():
        src = (BASE / name).read_text(encoding="utf-8")
        labels = PAT.findall(src)
        assert labels == expected, (name, "original major numbering", labels)
        assert ids.isdisjoint(labels), (name, "duplicate batch IDs")
        ids.update(labels)
        for env in ("examproblem","examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (
                name, "unpaired start", env
            )
            assert src.count(r"\end{" + env + "}") == len(expected), (
                name, "unpaired end", env
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "single ElegantBook master input")
    assert len(ids) == 28, "batch must have 28 original major labels"
    assert "forum:ecnu:2004:analysis:1" not in ids
    for j in (3,4,6):
        assert f"forum:buaa:2004:analysis:{j}" not in ids
    for other in BASE.glob("*.tex"):
        if other.name in FILES or other.name == "main.tex":
            continue
        older = set(PAT.findall(other.read_text(encoding="utf-8")))
        assert ids.isdisjoint(older), (other.name,"historical ID collision")
    print("PASS ECNU 2000(6), ECNU 2001(6), ECNU 2004(7), THU 2000(5), BUAA 2004(4)")
    print("PASS 28 unique major numbers, 28 paired solutions, five one-time master inputs")
    print("PASS pending damaged source problems excluded; no historical label collisions")
    print("PASS current cumulative 2912, other-university 804")
    print("NOTE math proofreading, source authenticity and PDF compilation remain separate")

if __name__ == "__main__":
    check()
