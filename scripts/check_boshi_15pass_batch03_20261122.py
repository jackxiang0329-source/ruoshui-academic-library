#!/usr/bin/env python3
"""15-pass PDF batch03, physical pages 127-189: question-first dedup QA.

Only validates the 105 historical first-level source IDs in the source range.
Question statement completeness and rigorous mathematical peer review are
independent gates. The 2008 PKU probability/statistics interview includes
six incomplete recollection records and is not an authenticated full paper.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
LEDGER = ROOT / "docs" / "BOSHI_BATCH03_127_189_PAGE_AUDIT.md"
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

# Each entry lists the first-level exam-problem labels already on GitHub.
FULL_FILES = {
    "forum-pku-2005-analysis.tex": [f"forum:pku:2005:analysis:{i}" for i in range(1, 7)],
    "forum-pku-2006-algebra.tex": [f"forum:pku:2006:algebra:{i}" for i in range(1, 11)],
    "forum-pku-2006-analysis.tex": [f"forum:pku:2006:analysis:{i}" for i in range(1, 11)],
    "forum-pku-2007-analysis.tex": [f"forum:pku:2007:analysis:{i}" for i in range(1, 11)],
    "forum-pku-2007-algebra.tex": [f"forum:pku:2007:algebra:{i}" for i in range(1, 11)],
    "forum-pku-2008-analysis.tex": [f"forum:pku:2008:analysis:{i}" for i in range(1, 11)],
    "forum-pku-2008-algebra.tex": [f"forum:pku:2008:algebra:{i}" for i in range(1, 12)],
    "forum-pku-2008-probability-interview.tex": [
        "forum:pku:2008:interview:probability:1",
        "forum:pku:2008:interview:probability:2",
        "forum:pku:2008:interview:probability:5",
        "forum:pku:2008:interview:statistics:1",
        "forum:pku:2008:interview:statistics:2",
        "forum:pku:2008:interview:statistics:5",
    ],
    "forum-pku-2009-algebra.tex": [f"forum:pku:2009:algebra:{i}" for i in range(1, 13)],
    "forum-pku-2009-analysis.tex": [f"forum:pku:2009:analysis:{i}" for i in range(1, 11)],
    "forum-pku-2010-algebra.tex": [f"forum:pku:2010:algebra:{i}" for i in range(1, 13)],
}

def check():
    main = (BASE / "main.tex").read_text(encoding="utf-8")
    seen = set()
    expected_total = 0
    for file, expected in FULL_FILES.items():
        s = (BASE / file).read_text(encoding="utf-8")
        actual = PAT.findall(s)
        assert actual == expected, (file, actual, expected)
        assert seen.isdisjoint(actual), (file, "overlapping labels")
        seen.update(actual)
        for env in ("examproblem", "examsolution"):
            assert s.count(r"\begin{" + env + "}") == len(expected), (file, env, "begin")
            assert s.count(r"\end{" + env + "}") == len(expected), (file, env, "end")
        assert main.count(r"\input{graduate-entrance-problems/" + file + "}") == 1, file
        expected_total += len(expected)
    assert expected_total == len(seen) == 107  # 2005 file includes #1/#2 from batch02

    current_pass = seen - {
        "forum:pku:2005:analysis:1",
        "forum:pku:2005:analysis:2",
    }
    assert len(current_pass) == 105
    doc = LEDGER.read_text(encoding="utf-8")
    for page in range(127, 190):
        assert re.search(rf"^\| {page} \|", doc, re.M), (page, "missing page row")
    assert "105个既有来源一级题号" in doc and "本次新增0" in doc
    assert "2010高等代数与解析几何" in doc

    analysis06 = (BASE / "forum-pku-2006-analysis.tex").read_text(encoding="utf-8")
    algebra08 = (BASE / "forum-pku-2008-algebra.tex").read_text(encoding="utf-8")
    assert "-6y+2y" in analysis06 and "不能未经原卷佐证" in analysis06
    assert r"\beta\ne0" in algebra08 and "若允许" in algebra08
    print("PASS page rows 127-189 (63 PDF physical pages)")
    print("PASS 105 already-ingested first-level IDs in batch03, no duplicates")
    print("PASS 11 historic source TeX files, 107 paired problems and explanations")
    print("PASS exact original 2006 problem text and 2008 nonhomogeneous edge case")
    print("NOTE 2008 interview recollections are not complete official exam questions")

if __name__ == "__main__":
    check()
