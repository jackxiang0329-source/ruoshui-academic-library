#!/usr/bin/env python3
"""Audit 33 ZJU 2000/2002/2003 source majors against the current repo ledger.

Source: Boshi Jiayuan 938-page SECONDARY problem/solution compilation,
PDF pages 694--700. ZJU 2000 analysis major 5 is intentionally pending,
NOT counted. This checks only structural links and identifiers; it does not
certify mathematical proofs, official-original completeness or a successful PDF.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PARTS = {
    "forum-zju-2000-algebra-01-06.tex": ("algebra",2000,list(range(1,7))),
    "forum-zju-2000-analysis-partial-01-04-06.tex": ("analysis",2000,[1,2,3,4,6]),
    "forum-zju-2002-algebra-01-09.tex": ("algebra",2002,list(range(1,10))),
    "forum-zju-2002-analysis-01-04.tex": ("analysis",2002,list(range(1,5))),
    "forum-zju-2003-algebra-01-09.tex": ("algebra",2003,list(range(1,10))),
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check() -> None:
    main = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2831, "latest ledger"
    assert other_university_count(progress) >= 723, "other-university ledger"
    assert "2831" in readme, "README ledger"
    all_labels = set()
    for name, (domain,year,numbered) in PARTS.items():
        src = (BASE / name).read_text(encoding="utf-8")
        labels = PAT.findall(src)
        wanted = [f"forum:zju:{year}:{domain}:{n}" for n in numbered]
        assert labels == wanted, (name, "number/source mismatch", labels)
        n = len(numbered)
        assert all_labels.isdisjoint(labels), (name, "batch label collision")
        all_labels.update(labels)
        for env in ("examproblem","examsolution"):
            assert src.count(r"\begin{" + env + "}") == n, (name,env,"start")
            assert src.count(r"\end{" + env + "}") == n, (name,env,"end")
        assert main.count(r"\input{graduate-entrance-problems/" + name + "}") == 1, (
            name, "missing/duplicated ElegantBook input"
        )
    assert len(all_labels) == 33
    assert "forum:zju:2000:analysis:5" not in all_labels, "unverified source 5 counted"
    for file in BASE.glob("*.tex"):
        if file.name in PARTS or file.name == "main.tex":
            continue
        previous = set(PAT.findall(file.read_text(encoding="utf-8")))
        assert all_labels.isdisjoint(previous), (file.name,"historical label collision")
    print("PASS: 33 numbered ZJU 2000/2002/2003 major items")
    print("PASS: 33 paired full solutions, 5 unique ElegantBook inclusions")
    print("PASS: no prior label collision, unresolved 2000 analysis #5 excluded")
    print("PASS: latest source ledger 2831, other universities 723")

if __name__ == "__main__":
    check()
