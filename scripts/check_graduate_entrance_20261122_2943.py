#!/usr/bin/env python3
"""Wuhan University 2007 mathematics-analysis source-major structural audit.

Verifies 9 original numbered MAJORS (first major with six subquestions),
nine paired LaTeX problem/solution environments, three unique ElegantBook
inputs, no historical ID collisions, cumulative ledger 2943, other schools
835, and explicit warnings for answer-only reconstructed questions.
The 938-page Boshi Jiayuan PDF is a SECONDARY solved compilation, pp392-397;
these source labels do NOT certify verbatim official problem statements.
The source has a documented wrong sign (alpha>3) and an uncertain radial cap
in the cone-shell flux problem; both are captured in ERRATA and SOURCE_GAPS.
This test alone is not a proof checker, XeLaTeX compiler, or PDF build.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-whu-2007-analysis-01-03.tex":
        [f"forum:whu:2007:analysis:{i}" for i in (1,2,3)],
    "forum-whu-2007-analysis-04-06.tex":
        [f"forum:whu:2007:analysis:{i}" for i in (4,5,6)],
    "forum-whu-2007-analysis-07-09.tex":
        [f"forum:whu:2007:analysis:{i}" for i in (7,8,9)],
}
PATTERN = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def audit() -> None:
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    ledger = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    errata = (BASE / "ERRATA.md").read_text(encoding="utf-8")
    gaps = (BASE / "SOURCE_GAPS.md").read_text(encoding="utf-8")

    assert source_total(ledger) >= 2943
    assert other_university_count(ledger) >= 835
    assert "2943" in readme
    assert "武汉大学2007数学分析第一大题第(2)问" in errata
    assert "武汉大学2007" in gaps, "missing source uncertainty record"

    ids = set()
    for name, expected in FILES.items():
        s = (BASE / name).read_text(encoding="utf-8")
        actual = PATTERN.findall(s)
        assert actual == expected, (name, "source major numbering", actual)
        assert ids.isdisjoint(actual), (name, "duplicate within new batch")
        ids.update(actual)
        for env in ("examproblem", "examsolution"):
            assert s.count(r"\begin{" + env + "}") == len(expected), (
                name, env, "opening count"
            )
            assert s.count(r"\end{" + env + "}") == len(expected), (
                name, env, "closing count"
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + name + "}"
        ) == 1, (name, "must appear exactly once in ElegantBook master")
    assert len(ids) == 9

    # The 2007 oral/interview question file already present is a separate
    # source; no cross-file reuse of original first-to-ninth MAJOR labels.
    for source in BASE.glob("*.tex"):
        if source.name in FILES or source.name == "main.tex":
            continue
        historic = set(PATTERN.findall(source.read_text(encoding="utf-8")))
        assert ids.isdisjoint(historic), (
            source.name, "historical major-label collision"
        )

    first = (BASE / "forum-whu-2007-analysis-01-03.tex").read_text(encoding="utf-8")
    assert first.count(r"\item") >= 6, "major 1 must preserve all six subparts"
    assert "原答案" in first and r"-\infty" in first, "negative-infinity erratum"
    third = (BASE / "forum-whu-2007-analysis-07-09.tex").read_text(encoding="utf-8")
    assert r"\sqrt2\,a" in third and "球坐标" in third, "radial ambiguity"
    assert "部分原始题面待核" in first, "incomplete original PDE declaration"
    print("PASS WHU 2007 analysis original majors 1-9: 3 + 3 + 3")
    print("PASS nine paired solutions, unique master references, no label conflicts")
    print("PASS first major's six subparts, provenance and mathematical errata")
    print("PASS current ledger 2943 and other universities 835")
    print("SOURCE WARNING: secondary answer compilation, reconstructed conditions")
    print("BUILD WARNING: math proof review and XeLaTeX success are separate checks")

if __name__ == "__main__":
    audit()
