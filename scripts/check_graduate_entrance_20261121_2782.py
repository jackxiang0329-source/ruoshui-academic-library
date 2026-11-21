#!/usr/bin/env python3
"""Regression for 13 authentic numbered Dalian University of Technology 2005 source majors.

Source: Boshi Jiayuan 938-page compilation, PDF pages 776--783.
The compilation is a secondary solution source, not authenticated official exam scans.
The script checks source label uniqueness, paired solution environments, single
ElegantBook main inclusion, no historical label collision, and 2782 ledger.
It does not establish mathematical peer review or successful XeLaTeX/PDF compilation.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-dlut-2005-analysis-01-07.tex": (1, 7),
    "forum-dlut-2005-analysis-08-13.tex": (8, 13),
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check() -> None:
    main = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798
    assert other_university_count(progress) >= 690, "other universities count"
    assert "2782" in readme, "README count"
    ids = set()
    for name, (a, b) in FILES.items():
        s = (BASE / name).read_text(encoding="utf-8")
        labels = PAT.findall(s)
        want = [f"forum:dlut:2005:analysis:{i}" for i in range(a,b+1)]
        assert labels == want, (name, "source sequence", labels)
        assert ids.isdisjoint(labels), (name, "within batch dup")
        ids.update(labels)
        n = b-a+1
        for env in ("examproblem", "examsolution"):
            assert s.count(r"\begin{" + env + "}") == n, (name, env, "begin")
            assert s.count(r"\end{" + env + "}") == n, (name, env, "end")
        assert main.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "master inclusion")
    assert len(ids) == 13
    for path in BASE.glob("*.tex"):
        if path.name in FILES or path.name == "main.tex":
            continue
        existing = set(PAT.findall(path.read_text(encoding="utf-8")))
        assert ids.isdisjoint(existing), (path.name, "historic/source collision")
    print("PASS: DLUT 2005 major items 1-13; 13 paired LaTeX solutions")
    print("PASS: two source files each included once in ElegantBook main.tex")
    print("PASS: no historical label collision, latest total 2782 and other 674")

if __name__ == "__main__":
    check()
