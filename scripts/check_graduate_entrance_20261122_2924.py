#!/usr/bin/env python3
"""Audit three *partially transcribed* original major IDs, not three complete exams.

PDF source: Boshi Jiayuan 938p compilation, pp 625--626, 696, 728.
Every item is marked PARTIAL: source subquestions still unreadable/missing.
Verify exact source labels, solution pairing, ElegantBook inclusion, no
historical label collision, explicit unresolved items and 2924/816 ledger.
Structural QA does not validate source authenticity, proof correctness or PDF.
"""
from pathlib import Path
from graduate_entrance_ledger import source_total, other_university_count
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
FILES = {
    "forum-zju-2000-analysis-major05-partial-02-03.tex":
        ["forum:zju:2000:analysis:5"],
    "forum-ecnu-2004-analysis-major01-verified-parts.tex":
        ["forum:ecnu:2004:analysis:1"],
    "forum-nankai-2004-analysis-major09-partial-01.tex":
        ["forum:nankai:2004:analysis:9"],
}
LABEL = re.compile(r"\\begin\{examproblem\}\{([^}]+)\}")

def check():
    master = (BASE / "main.tex").read_text(encoding="utf-8")
    progress = (BASE / "PROGRESS.md").read_text(encoding="utf-8")
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    errata = (BASE / "ERRATA.md").read_text(encoding="utf-8")

    assert source_total(progress) >= 2924
    assert other_university_count(progress) >= 816
    assert "2924" in readme
    assert "3条仍为部分完成" in readme
    assert "浙江大学2000年数学分析第五大题" in errata
    assert "华东师范大学2004年数学分析第一大题" in errata
    assert "南开大学2004年数学分析第九题" in errata

    ids = set()
    for filename, expected in FILES.items():
        source = (BASE / filename).read_text(encoding="utf-8")
        actual = LABEL.findall(source)
        assert actual == expected, (filename, "source-ID/order mismatch", actual)
        assert ids.isdisjoint(actual), (filename, "current batch collision")
        ids.update(actual)
        for env in ("examproblem", "examsolution"):
            assert source.count(r"\begin{" + env + "}") == len(expected), (
                filename, env, "start count"
            )
            assert source.count(r"\end{" + env + "}") == len(expected), (
                filename, env, "end count"
            )
        assert master.count(
            r"\input{graduate-entrance-problems/" + filename + "}"
        ) == 1, (filename, "ElegantBook include count")
        assert any(token in source for token in ("部分录入","暂不认证","题面缺失")), (
            filename, "source-status warning missing"
        )
    assert len(ids) == 3

    for path in BASE.glob("*.tex"):
        if path.name in FILES or path.name == "main.tex":
            continue
        old = set(LABEL.findall(path.read_text(encoding="utf-8")))
        assert ids.isdisjoint(old), (path.name, "historical source-ID collision")

    assert "2\\pi}{5}" in (BASE / "forum-zju-2000-analysis-major05-partial-02-03.tex").read_text(encoding="utf-8"), (
        "ZJU half-sphere reference-value correction missing"
    )
    print("PASS: 3 original major labels (ZJU2000 #5, ECNU2004 #1, Nankai2004 #9)")
    print("PASS: 3 paired partial solutions and three one-time ElegantBook inputs")
    print("PASS: historical source-ID collision check, current ledger 2924, other 816")
    print("PARTIAL: unresolved subquestions remain, no claim of all-parts completeness")

if __name__ == "__main__":
    check()
