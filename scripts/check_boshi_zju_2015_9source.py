#!/usr/bin/env python3
"""ZJU 2015 algebra source-page audit: 9 original major numbers from PDF 518-519.

Checks source-major IDs 1-9, pairings, one-time ElegantBook inclusions,
and explicit warning of the malformed original #2/#5 and incomplete #10.
This is structural QA, not official-paper authentication or PDF build proof.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-zju-2015-algebra-01-05.tex": list(range(1, 6)),
    "forum-zju-2015-algebra-06-09.tex": list(range(6, 10)),
}
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check():
    all_ids = []
    main = (BASE / "main.tex").read_text(encoding="utf-8")
    for fn, numbers in FILES.items():
        src = (BASE / fn).read_text(encoding="utf-8")
        expected = [f"forum:zju:2015:algebra:{i}" for i in numbers]
        actual = PAT.findall(src)
        assert actual == expected, (fn, actual)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (fn, env)
            assert src.count(r"\end{" + env + "}") == len(expected), (fn, env)
        assert main.count(r"\input{graduate-entrance-problems/" + fn + "}") == 1
        all_ids.extend(actual)
    assert len(set(all_ids)) == len(all_ids) == 9
    for path in BASE.glob("*.tex"):
        if path.name in FILES or path.name == "main.tex":
            continue
        assert set(PAT.findall(path.read_text(encoding="utf-8"))).isdisjoint(all_ids), path
    first = (BASE / "forum-zju-2015-algebra-01-05.tex").read_text(encoding="utf-8")
    second = (BASE / "forum-zju-2015-algebra-06-09.tex").read_text(encoding="utf-8")
    assert "反例" in first and "缺失前提" in first
    assert "第10题" in second and "暂不计数" in second
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert "2971" in ledger and "1012" in ledger and "863" in ledger
    assert "2015" in (BASE / "SOURCE_GAPS.md").read_text(encoding="utf-8")
    print("PASS ZJU2015 9 sourced original-major numbers, 9 independent solution environments")
    print("PASS 2 unique main inputs, no historical ID collisions")
    print("PASS malformed #2/#5 marked, incomplete #10 not counted")
    print("NOTE source is a third-party PDF page, not authenticated official paper")

if __name__ == "__main__":
    check()
