#!/usr/bin/env python3
"""Scan-source structural audit for the second 2026-11-21 graduate-exam intake.

This validates labels, TeX environments, source classes, main.tex inclusion,
and progress accounting. It does not independently prove mathematical correctness.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total
import re

ROOT = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
EXPECTED = {
    "fecit-ch09-point01-10-13-point02-1-9.tex": ("fecit:", 13),
    "fecit-ch09-point02-10-15.tex": ("fecit:", 6),
    "fecit-ch09-point02-16-22.tex": ("fecit:", 7),
    "fecit-ch09-point02-23-25-point03-1-4.tex": ("fecit:", 7),
    "liu-yi-ch16-euclidean-10-19.tex": ("liu:16.2.1:", 10),
    "liu-yi-ch16-euclidean-20-22.tex": ("liu:16.2.1:", 3),
    "forum-whu-2015-algebra.tex": ("forum:whu:2015:algebra:", 8),
}
START = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def main():
    master = (ROOT / "main.tex").read_text(encoding="utf-8")
    progress = (ROOT / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798
    labels = set()
    total = 0
    for filename, (prefix, n) in EXPECTED.items():
        s = (ROOT / filename).read_text(encoding="utf-8")
        these = START.findall(s)
        assert len(these) == n, (filename, len(these), n)
        assert len(re.findall(r"\\end\{examproblem\}", s)) == n, filename
        assert len(re.findall(r"\\begin\{examsolution\}", s)) == n, filename
        assert len(re.findall(r"\\end\{examsolution\}", s)) == n, filename
        assert all(k.startswith(prefix) for k in these), filename
        assert len(set(these)) == n, (filename, "duplicate labels")
        assert not labels.intersection(these), (filename, "cross-batch duplicates")
        labels.update(these)
        total += n
        needle = r"\input{graduate-entrance-problems/" + filename + "}"
        assert master.count(needle) == 1, (filename, "not included exactly once")
    assert total == 54
    for texfile in ROOT.glob("*.tex"):
        if texfile.name in EXPECTED:
            continue
        other = set(START.findall(texfile.read_text(encoding="utf-8")))
        assert not labels.intersection(other), (texfile.name, "conflicting labels")
    print("OK: 54 scan-located problems, 54 solutions, 7 unique TeX files from historical 54-item batch; latest ledger 2603.")

if __name__ == "__main__":
    main()
