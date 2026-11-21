#!/usr/bin/env python3
"""15-pass source PDF audit, batch 02 (physical PDF pages 64–126).

The 938-page Boshi Jiayuan scan contains 76 existing CAS/PKU first-level
source numbers within these pages. Check by source IDs and examproblem/
examsolution pairings, without creating duplicate questions for source gaps.
This does not certify all prior mathematical proofs or PDF compilation.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

EXPECTED = {
    "forum-cas-2007.tex": {
        "forum:cas:2007:analysis": set(range(1, 11)),
        "forum:cas:2007:algebra": {1,3,4,5,6,7,8,9},
    },
    "forum-cas-2008.tex": {
        "forum:cas:2008:analysis": {1,2,3,4,6,7},
    },
    "forum-cas-2009.tex": {
        "forum:cas:2009:algebra": {1,2},
    },
    "forum-cas-2010-algebra.tex": {
        "forum:cas:2010:algebra": set(range(1,9)),
    },
    "forum-cas-2010-analysis.tex": {
        "forum:cas:2010:analysis": set(range(1,11)),
    },
    "forum-cas-interview.tex": {
        "forum:cas:interview": set(range(1,5)),
    },
    "forum-cas-2015-algebra.tex": {
        "forum:cas:2015:algebra": set(range(1,9)),
    },
    "forum-pku-2001-algebra.tex": {
        "forum:pku:2001:algebra": set(range(1,8)),
    },
    "forum-pku-2002-algebra.tex": {
        "forum:pku:2002:algebra": {3,4,5,6,7},
    },
    "forum-pku-2005-algebra.tex": {
        "forum:pku:2005:algebra": set(range(1,7)),
    },
    "forum-pku-2005-analysis.tex": {
        "forum:pku:2005:analysis": set(range(1,7)),
    },
}

def check():
    seen = set()
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    for file, groups in EXPECTED.items():
        text = (BASE / file).read_text(encoding="utf-8")
        labels = PAT.findall(text)
        full = {f"{prefix}:{i}" for prefix, ns in groups.items() for i in ns}
        assert set(labels) == full and len(labels) == len(full), (file, labels)
        assert seen.isdisjoint(full), (file, "duplicate source ID")
        seen.update(full)
        for env in ("examproblem", "examsolution"):
            assert text.count(r"\begin{" + env + "}") == len(full), (file, env, "begin")
            assert text.count(r"\end{" + env + "}") == len(full), (file, env, "end")
        imp = r"\input{graduate-entrance-problems/" + file + "}"
        assert master.count(imp) == 1, (file, "missing or duplicate master input")
    # PKU 2005 analysis extends beyond page126: only #1/#2 counted in batch02.
    pku = {f"forum:pku:2005:analysis:{j}" for j in (1,2)}
    assert pku.issubset(seen)
    assert len(seen) == 80, len(seen)  # includes four PKU analysis #3..#6 outside batch
    assert len(seen - {f"forum:pku:2005:analysis:{j}" for j in (3,4,5,6)}) == 76
    cas2007 = (BASE / "forum-cas-2007.tex").read_text(encoding="utf-8")
    cas2008 = (BASE / "forum-cas-2008.tex").read_text(encoding="utf-8")
    assert "forum:cas:2007:algebra:2" not in PAT.findall(cas2007)
    assert "forum:cas:2008:analysis:5" not in PAT.findall(cas2008)
    assert "实根总数恰为三个" in cas2008
    assert "原题要求证明" in cas2008
    audit = (ROOT / "docs" / "BOSHI_BATCH02_064_126_PAGE_AUDIT.md").read_text(
        encoding="utf-8"
    )
    for p in range(64,127):
        assert re.search(rf"^\| {p} \|", audit, re.M), ("missing PDF physical page", p)
    assert "已有题号76" in audit and "新增0" in audit
    print("PASS PDF pages 64-126: 63 indexed physical pages")
    print("PASS 76 historic first-level source IDs, no duplicates or new labels")
    print("PASS 11 source TeX files and paired answers/master imports")
    print("PASS source gaps: CAS2007 algebra #2; CAS2008 analysis #5")
    print("PASS CAS2008 source claim of two roots is flagged as wrong (three roots)")
    print("NOTE source originals #1/#2 in PKU2002 are not present in the compilation")

if __name__ == "__main__":
    check()
