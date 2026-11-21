#!/usr/bin/env python3
"""Wuhan University 2013 mathematics analysis 1-9, 2014 analysis 1.

Checks 10 original-source MAJOR numbers, 10 paired TeX solution environments,
single ElegantBook inclusion for each of four new files, historical source
ID disjointness, current 2934 source tally / 826 other-university tally,
and explicit PARTIAL SOURCE warning for Wuhan 2013 #5.

Inputs are from Boshi Jiayuan's 938p SECONDARY COMPILATION, pp425-442.
No automated structural test certifies official question wording, math
peer review, a XeLaTeX build, or that all parts of 2013 #5 were recovered.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"

FILES = {
    "forum-whu-2013-analysis-01-03.tex": [
        f"forum:whu:2013:analysis:{i}" for i in (1,2,3)
    ],
    "forum-whu-2013-analysis-04-06.tex": [
        f"forum:whu:2013:analysis:{i}" for i in (4,5,6)
    ],
    "forum-whu-2013-analysis-07-09.tex": [
        f"forum:whu:2013:analysis:{i}" for i in (7,8,9)
    ],
    "forum-whu-2014-analysis-01.tex": [
        "forum:whu:2014:analysis:1"
    ],
}
PROBLEM = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def main():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    errata = (BASE / "ERRATA.md").read_text(encoding="utf-8")
    gaps = (BASE / "SOURCE_GAPS.md").read_text(encoding="utf-8")

    assert source_total(ledger) >= 2934, "latest total"
    assert other_university_count(ledger) >= 826, "other-university count"
    assert "2934" in readme
    assert "武汉大学2013数学分析第五大题" in errata
    assert "武汉大学2013年数分第5题" in gaps

    new_ids = set()
    total = 0
    for filename, expected in FILES.items():
        source = (BASE / filename).read_text(encoding="utf-8")
        actual = PROBLEM.findall(source)
        assert actual == expected, (filename, "source numbering", actual)
        assert new_ids.isdisjoint(actual), (filename, "new-label collision")
        new_ids.update(actual)
        total += len(actual)

        for env in ("examproblem", "examsolution"):
            assert source.count(r"\begin{" + env + "}") == len(expected), (
                filename, env, "incorrect begin count"
            )
            assert source.count(r"\end{" + env + "}") == len(expected), (
                filename, env, "incorrect end count"
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + filename + "}"
        ) == 1, (filename, "master must include exactly once")

    assert total == 10 and len(new_ids) == 10
    partial = (BASE / "forum-whu-2013-analysis-04-06.tex").read_text(
        encoding="utf-8"
    )
    assert "原偏微分方程左端在参考解中缺失" in partial
    assert "原卷完整" in partial
    # An independent school/year question ID should not collide with any
    # previously filed exam major in the repository.
    for file in BASE.glob("*.tex"):
        if file.name in FILES or file.name == "main.tex":
            continue
        historical = set(PROBLEM.findall(file.read_text(encoding="utf-8")))
        assert new_ids.isdisjoint(historical), (
            file.name, "collision with historical major ID"
        )

    old2014 = (BASE / "forum-whu-2014-analysis-2-7.tex").read_text(
        encoding="utf-8"
    )
    assert "forum:whu:2014:analysis:2" in old2014
    assert "forum:whu:2014:analysis:7" in old2014
    assert "forum:whu:2014:analysis:1" not in old2014

    print("PASS WHU 2013 nine numbered majors and WHU 2014 first major")
    print("PASS 10 paired explanations, four single TeX master inputs")
    print("PASS disjoint from other recorded original source labels")
    print("PASS 2013 #5 still marked PARTIAL; 2934 total, 826 other-university")
    print("NOTE Secondary compilation: not official-verbatim authenticated")
    print("NOTE PDF build and mathematical peer review must be verified separately")

if __name__ == "__main__":
    main()
