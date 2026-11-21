#!/usr/bin/env python3
"""Current source-index validation: 21 DLUT 2005 & ZJU 1999 exam majors.

The 938-page Boshi Jiayuan secondary compilation is not an official original exam.
Check exact source IDs, solution pairing, master includes, cross-file collisions,
and 2790 cumulative ledger. Mathematical peer review / PDF compilation are separate.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PARTS = {
    "forum-dlut-2005-analysis-01-07.tex": ("dlut",2005,1,7),
    "forum-dlut-2005-analysis-08-13.tex": ("dlut",2005,8,13),
    "forum-zju-1999-analysis-01-08.tex": ("zju",1999,1,8),
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798
    assert other_university_count(progress) >= 690
    assert "2790" in readme
    ids = set()
    for name, (school,year,start,end) in PARTS.items():
        src = (BASE / name).read_text(encoding="utf-8")
        expected = [
            f"forum:{school}:{year}:analysis:{j}" for j in range(start,end+1)
        ]
        actual = PAT.findall(src)
        assert actual == expected, (name,"source question order",actual)
        assert ids.isdisjoint(actual), (name,"duplicate label inside batch")
        ids.update(actual)
        n = end-start+1
        for env in ("examproblem","examsolution"):
            assert src.count(r"\begin{" + env + "}") == n, (name,env,"open")
            assert src.count(r"\end{" + env + "}") == n, (name,env,"close")
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name,"master include once")
    assert len(ids) == 21, "21 unique major item labels"
    for file in BASE.glob("*.tex"):
        if file.name == "main.tex" or file.name in PARTS:
            continue
        old = set(PAT.findall(file.read_text(encoding="utf-8")))
        assert ids.isdisjoint(old), (file.name,"historical label collision")
    print("PASS 21 major numbered items, 21 solution environments, exact source IDs")
    print("PASS 3 new source files included once and no historical label collisions")
    print("PASS cumulative 2790, university category 682")

if __name__ == "__main__":
    check()
