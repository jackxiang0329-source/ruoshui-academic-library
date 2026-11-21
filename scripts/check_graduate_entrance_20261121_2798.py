#!/usr/bin/env python3
"""Current regression: 29 PDF-sourced majors (DLUT 2005 and ZJU 1999).

Secondary 938-page Boshi Jiayuan solutions are not authenticated official exam scans.
Checks original-source major number sequence, paired solutions, master inclusion,
collision with earlier IDs, source ledger 2798 & other-university category 690.
Does not certify mathematical peer review or successful TeX/PDF build.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-dlut-2005-analysis-01-07.tex": ("dlut",2005,"analysis",1,7),
    "forum-dlut-2005-analysis-08-13.tex": ("dlut",2005,"analysis",8,13),
    "forum-zju-1999-analysis-01-08.tex": ("zju",1999,"analysis",1,8),
    "forum-zju-1999-algebra-01-08.tex": ("zju",1999,"algebra",1,8),
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check():
    main = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798
    assert other_university_count(progress) >= 690
    assert "2798" in readme
    ids = set()
    for name,(school,year,domain,start,end) in FILES.items():
        src = (BASE / name).read_text(encoding="utf-8")
        n = end-start+1
        labels = PAT.findall(src)
        expected = [
            f"forum:{school}:{year}:{domain}:{j}" for j in range(start,end+1)
        ]
        assert labels == expected, (name,"exact original order",labels)
        assert ids.isdisjoint(labels), (name,"batch label collision")
        ids.update(labels)
        for env in ("examproblem","examsolution"):
            assert src.count(r"\begin{" + env + "}") == n, (name,env,"begin")
            assert src.count(r"\end{" + env + "}") == n, (name,env,"end")
        assert main.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name,"single master input")
    assert len(ids) == 29
    for file in BASE.glob("*.tex"):
        if file.name in FILES or file.name=="main.tex":
            continue
        old = set(PAT.findall(file.read_text(encoding="utf-8")))
        assert ids.isdisjoint(old), (file.name,"historical label collision")
    print("PASS DLUT 2005 math analysis 13, ZJU 1999 math analysis 8, algebra 8")
    print("PASS 29 unique major labels, 29 paired LaTeX solutions")
    print("PASS 4 unique ElegantBook includes, historical ID noncollision")
    print("PASS latest ledger 2798, other-university ledger 690")

if __name__=="__main__":
    check()
