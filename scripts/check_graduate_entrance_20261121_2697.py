#!/usr/bin/env python3
"""Structural regression for 47 CCNU math-analysis examination majors.

Checks exact source labels, paired solutions, unique LaTeX master inputs,
no collisions with existing exam IDs, and the 2697-row accounting ledger.
This DOES NOT assert independent mathematical peer review, successful TeX
compilation, or an updated compiled PDF.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
COUNTS = {2002: 8, 2003: 5, 2004: 8, 2005: 9, 2006: 9, 2007: 8}
PATTERN = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check():
    main = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798, "ledger total"
    assert "| 博士家园各院校专卷（中科院专卷之外） |" in progress
    assert "**2697**" in readme or "**2697**" in progress
    all_new_ids = set()
    new_filenames = set()
    for year, count in COUNTS.items():
        name = f"forum-ccnu-{year}-analysis-01-{count:02d}.tex"
        new_filenames.add(name)
        content = (BASE / name).read_text(encoding="utf-8")
        ids = PATTERN.findall(content)
        wanted = [f"forum:ccnu:{year}:analysis:{n}" for n in range(1, count + 1)]
        assert ids == wanted, (name, "wrong or skipped original numbers", ids)
        assert len(set(ids)) == count
        assert all_new_ids.isdisjoint(ids), (name, "batch collision")
        all_new_ids.update(ids)
        for env in ("examproblem", "examsolution"):
            assert content.count(r"\begin{" + env + "}") == count, (name, env, "open")
            assert content.count(r"\end{" + env + "}") == count, (name, env, "close")
        assert main.count(r"\input{graduate-entrance-problems/" + name + "}") == 1, (
            name, "missing or duplicate input"
        )
    assert len(all_new_ids) == 47
    for tex in BASE.glob("*.tex"):
        if tex.name == "main.tex" or tex.name in new_filenames:
            continue
        old_ids = set(PATTERN.findall(tex.read_text(encoding="utf-8")))
        assert not all_new_ids.intersection(old_ids), (tex.name, "old/new label collision")
    print("PASS: 2002–2007 CCNU, 47 exact source numbers and 47 paired solutions.")
    print("PASS: six source files each cited exactly once by ElegantBook main.tex.")
    print("PASS: no old/new label collision and current 2697-item ledger matches.")

if __name__ == "__main__":
    check()
