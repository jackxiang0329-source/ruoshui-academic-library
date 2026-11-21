#!/usr/bin/env python3
"""Strict structure gate for 42 ZJU 2000-2004 original-source majors.

Scanned source: Boshi Jiayuan 938-page secondary source, PDF pages 694-704.
Numbers count ORIGINAL MAJOR items; internal subquestions are not separate items.
The unverified 2000 analysis fifth major is excluded and logged as pending.
Verifies labels, paired answer environments, one master include per source,
cross-file label collision and 2840 cumulative ledger. Mathematical peer review
and successful XeLaTeX/PDF build must be established separately.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PARTS = {
    "forum-zju-2000-algebra-01-06.tex": ("algebra",2000,[1,2,3,4,5,6]),
    "forum-zju-2000-analysis-partial-01-04-06.tex": ("analysis",2000,[1,2,3,4,6]),
    "forum-zju-2002-algebra-01-09.tex": ("algebra",2002,list(range(1,10))),
    "forum-zju-2002-analysis-01-04.tex": ("analysis",2002,[1,2,3,4]),
    "forum-zju-2003-algebra-01-09.tex": ("algebra",2003,list(range(1,10))),
    "forum-zju-2004-algebra-01-09.tex": ("algebra",2004,list(range(1,10))),
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2840, "latest ledger"
    assert other_university_count(progress) >= 732, "other-university ledger"
    assert "2840" in readme, "README latest cumulative"
    seen = set()
    for name, (domain, year, numbers) in PARTS.items():
        source = (BASE / name).read_text(encoding="utf-8")
        expected = [f"forum:zju:{year}:{domain}:{num}" for num in numbers]
        actual = PAT.findall(source)
        assert actual == expected, (name, "source number/order", actual)
        assert seen.isdisjoint(actual), (name, "intra-batch ID collision")
        seen.update(actual)
        for env in ("examproblem", "examsolution"):
            assert source.count(r"\begin{" + env + "}") == len(expected), (
                name, "missing/extra start", env
            )
            assert source.count(r"\end{" + env + "}") == len(expected), (
                name, "missing/extra end", env
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "ElegantBook master input")
    assert len(seen) == 42, "new original major count"
    assert "forum:zju:2000:analysis:5" not in seen, "unverified original major"
    for old in BASE.glob("*.tex"):
        if old.name == "main.tex" or old.name in PARTS:
            continue
        previous = set(PAT.findall(old.read_text(encoding="utf-8")))
        assert seen.isdisjoint(previous), (old.name, "historical duplicate label")
    print("PASS 42 original majors, 42 paired solutions, six TeX sources")
    print("PASS original labels, one ElegantBook include each, no old/new collision")
    print("PASS unverified ZJU 2000 analysis #5 excluded, latest total 2840 and other 732")

if __name__ == "__main__":
    check()
