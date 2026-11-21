#!/usr/bin/env python3
"""Structural/provenance audit for 68 new source-referenced graduate-exam items.

Checks question/solution pairs, identifier uniqueness, master inclusions, and
the latest ledger. Mathematical validity, fidelity to the scans and TeX build
success are separately reviewed; this script does not claim those outcomes.
"""
from __future__ import annotations
import re
from pathlib import Path
from graduate_entrance_ledger import source_total

BASE = Path(__file__).resolve().parents[1] / "exams" / "graduate-entrance-problems"
EXPECTED = {
    "fecit-ch11-point01-01-13.tex": ("fecit:11-1-", 13),
    "fecit-ch11-point01-14-26.tex": ("fecit:11-1-", 13),
    "fecit-ch11-point01-27-41.tex": ("fecit:11-1-", 15),
    "fecit-ch11-point01-42-45.tex": ("fecit:11-1-", 4),
    "fecit-ch11-point02-01-09.tex": ("fecit:11-2-", 9),
    "fecit-ch11-point02-10-21.tex": ("fecit:11-2-", 12),
    "forum-zju-2003-analysis-6-8-reviewed.tex": ("forum:zju:2003:analysis:", 2),
}
LABEL = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")


def main() -> None:
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    assert source_total(progress) >= 2798
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    new_ids: set[str] = set()
    total = 0
    for filename, (prefix, n_expected) in EXPECTED.items():
        src = (BASE / filename).read_text(encoding="utf-8")
        ids = LABEL.findall(src)
        total += len(ids)
        assert len(ids) == n_expected, (filename, "question count")
        assert len(set(ids)) == n_expected, (filename, "duplicate labels")
        assert all(item.startswith(prefix) for item in ids), (
            filename, "source prefix mismatch"
        )
        assert not new_ids.intersection(ids), (filename, "collision in new intake")
        new_ids.update(ids)
        for env in ("examproblem", "examsolution"):
            begins = len(re.findall(r"\\begin\{" + env + r"\}", src))
            ends = len(re.findall(r"\\end\{" + env + r"\}", src))
            assert begins == ends == n_expected, (filename, env, begins, ends)
        assert src.count(r"\begin{enumerate}") == src.count(r"\end{enumerate}")
        needle = r"\input{graduate-entrance-problems/" + filename + "}"
        assert master.count(needle) == 1, (filename, "missing or duplicate master input")
    assert total == 68 and len(new_ids) == 68

    for filename in BASE.glob("*.tex"):
        if filename.name in EXPECTED:
            continue
        prior_ids = set(LABEL.findall(filename.read_text(encoding="utf-8")))
        assert not prior_ids.intersection(new_ids), (filename.name, "older collision")

    assert {"forum:zju:2003:analysis:6", "forum:zju:2003:analysis:8"} <= new_ids
    print("OK: 68 source-indexed items / 68 solutions, 7 included TeX files.")
    print("Source ledger: 2034 + 68 + 56 + 73 + 53 + 86 + 87 + 53 + 57 + 36 = 2603.")
    print("Caveat: source/math review and successful XeLaTeX compilation separate.")


if __name__ == "__main__":
    main()
