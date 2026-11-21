#!/usr/bin/env python3
"""Boshi Jiayuan PDF physical pages 1-63: source-major dedup audit.

Checks the EXISTING 2000-2006 CAS exam source ID map.
Source PDF: user-provided 938-page 2010 Boshi Jiayuan compilation.
This checks structure only; it does not certify word-for-word page OCR
or independent mathematical correctness of all original solutions.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
MASTER = (BASE / "main.tex").read_text(encoding="utf-8")
PAT = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")
FILES = {
    "forum-cas-2000.tex": {"analysis": set(range(1, 7)), "algebra": set(range(1, 6))},
    "forum-cas-2001.tex": {"algebra": set(range(1, 7))},
    "forum-cas-2002.tex": {"algebra": set(range(1, 7))},
    "forum-cas-2003.tex": {"analysis": set(range(1, 10)), "algebra": set(range(1, 8))},
    "forum-cas-2004.tex": {"analysis": set(range(1, 11)), "algebra": set(range(1, 9))},
    "forum-cas-2005.tex": {"analysis": {1, 2, 4, 5, 6, 7, 8, 9, 10}, "algebra": set(range(1, 9))},
    "forum-cas-2006.tex": {"analysis": set(range(1, 11)), "algebra": set(range(1, 10))},
}

def check():
    seen = set()
    total = 0
    for fn, kinds in FILES.items():
        src = (BASE / fn).read_text(encoding="utf-8")
        old_ids = PAT.findall(src)
        expected = {
            f"forum:cas:{fn.split('-')[2].split('.')[0]}:{kind}:{num}"
            for kind, numbers in kinds.items() for num in numbers
        }
        assert len(old_ids) == len(expected), (fn, len(old_ids), len(expected))
        assert set(old_ids) == expected, (fn, sorted(expected - set(old_ids)))
        assert seen.isdisjoint(old_ids), "duplicate source-major IDs across source files"
        seen.update(old_ids)
        for env in ("examproblem", "examsolution"):
            assert src.count(r"\begin{" + env + "}") == len(expected), (fn, env)
            assert src.count(r"\end{" + env + "}") == len(expected), (fn, env)
        inc = r"\input{graduate-entrance-problems/" + fn + "}"
        assert MASTER.count(inc) == 1, (fn, "master duplicate/missing")
        total += len(expected)
    assert total == len(seen) == 93
    pdf_ledger = (ROOT / "docs" / "BOSHI_15_PASS_SOURCE_LEDGER.md").read_text(
        encoding="utf-8"
    )
    assert "938" in pdf_ledger and "93" in pdf_ledger
    assert "2005" in pdf_ledger and "第3" in pdf_ledger
    print("PASS 93 existing source-major IDs, 7 historical CAS TeX files")
    print("PASS 93 paired question/solution blocks, unique ElegantBook imports")
    print("PASS source omission 2005 CAS analysis #3 not newly invented")
    print("NOTE added 0 original source IDs in physical PDF pages 1-63")

if __name__ == "__main__":
    check()
