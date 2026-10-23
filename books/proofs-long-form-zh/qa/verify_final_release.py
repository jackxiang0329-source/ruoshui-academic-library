#!/usr/bin/env python3
"""Full-book six-round release regression (static checks, no PDF/ZIP creation).
Does not certify visual fidelity or establish that XeLaTeX was run successfully.
"""
from collections import Counter
from pathlib import Path
import re

BOOK = Path(__file__).resolve().parent.parent
CHAPTERS = BOOK / "chapters"
FIGURES = BOOK / "figures"
EXPECTED_EXERCISES = {1: 28, 2: 30, 3: 38, 4: 31, 5: 28,
                      6: 11, 7: 16, 8: 30, 9: 36}
EXPECTED_CHAPTER_FILES = {1: 5, 2: 5, 3: 4, 4: 6, 5: 8,
                          6: 5, 7: 9, 8: 6, 9: 7}


def source(name):
    path = BOOK / name
    assert path.is_file(), f"Missing required source: {name}"
    return path.read_text(encoding="utf-8")


def audit_complete_includes_and_count():
    main = source("main.tex")
    listed = re.findall(r"\\input\{chapters/(ch\d\d-[^}]+\.tex)\}", main)
    actual = sorted(p.name for p in CHAPTERS.glob("ch*.tex"))
    assert len(actual) == 55, (len(actual), actual)
    assert sorted(listed) == actual, (
        "Chapter sources missing, included twice, or omitted from main.tex",
        sorted(set(actual) - set(listed)), sorted(set(listed) - set(actual)))
    assert len(set(listed)) == len(listed), "Repeated source input"
    assert main.count(r"\chapter*{原著信息与译稿说明}") == 1
    assert main.count(r"\tableofcontents") == 1
    assert r"\documentclass[cn,simple]{elegantbook}" in main
    assert r"\geometry{a4paper," in main
    assert r"\input{cover/proof-cover.tex}" in main
    assert source("cover/proof-cover.tex")
    cls = source("elegantbook.cls")
    assert r"\ProvidesClass{elegantbook}[2026/05/01 v4.7 ElegantBook document class]" in cls
    assert r"\LoadClass[a4paper,oneside]{book}" in cls
    assert source("elegant_proofs_compat.tex")
    counts = Counter()
    part_counts = Counter()
    for name in actual:
        ch = int(name[2:4])
        s = source("chapters/" + name)
        counts[ch] += s.count(r"\begin{qexercise}")
        part_counts[ch] += 1
    assert dict(counts) == EXPECTED_EXERCISES, (counts, EXPECTED_EXERCISES)
    assert dict(part_counts) == EXPECTED_CHAPTER_FILES, part_counts
    assert sum(counts.values()) == 248
    assert sum(s.count(r"\chapter{") for s in (
        source("chapters/" + n) for n in actual)) == 9
    print("Final: 55 chapter TeX files, 9 chapters, 248 exercises, official ElegantBook 4.7 A4 baseline: OK")


def audit_draft_markers():
    # Source-file scan, not documentation/QA, whose historical logs retain
    # legitimately quoted old errors.  Comments are included deliberately.
    residue = ("本轮结束", "待校勘", "待修订", "在线编译", "草稿",
               "TODO", "FIXME", "TBD", "\ufffd")
    paths = [BOOK / "main.tex", *CHAPTERS.glob("*.tex"),
             *FIGURES.glob("*.tex")]
    offenders = []
    for path in paths:
        s = path.read_text(encoding="utf-8")
        for term in residue:
            if term in s:
                offenders.append((path.relative_to(BOOK).as_posix(), term))
    assert not offenders, f"Draft marker/editorial residue: {offenders}"
    assert "继续逐页审校" not in source("main.tex")
    print("Final: no draft-stage markers in printed source or diagrams: OK")


def audit_six_rounds_mathematical_corrections():
    c1 = source("chapters/ch01-2.tex")
    c4 = source("chapters/ch04-exercises.tex")
    c5 = source("chapters/ch05-exercises-1.tex")
    c7 = source("chapters/ch07-game-2.tex")
    c8 = source("chapters/ch08-exercises-1.tex")
    c9 = source("chapters/ch09-group-2.tex")
    ex35 = source("figures/ch09-ex35.tex")
    triangle = source("figures/ch09-group-triangles.tex")
    assert "人口与发量假设" in c1
    assert r"\frac13+\cdots+\frac1{2^n-1}" in c4
    assert r"\textbf{唯一确定}" in c5
    assert r"f(x)=1/x" in c5 and "非零首项" in c5
    assert c7.count(r"\boardstate{") == 7
    assert "选第 $2$ 行第 $3$ 列" in c7
    assert r"k(x)=x^5+2" in c8 and r"k(x)=x/5+2" not in c8
    assert c8.count(r"\pairsets{") == 4
    assert "先右后左" in c9 and r"g_4\circ g_2" in c9
    assert r"g_2\circ g_4" in c9
    assert "0=6" in source("chapters/ch09-group-1.tex")
    assert "原书紧接此处有一处文字矛盾" not in source("chapters/ch09-3.tex")
    for pos in ("(0,4.6)", "(4.3,4.6)", "(8.6,4.6)",
                "(0,0)", "(4.3,0)", "(8.6,0)"):
        assert pos in ex35, ("Missing original relationship panel", pos)
    assert r"\rotatebox{-120}{F}" in triangle
    assert r"\rotatebox{-240}{\reflectbox{F}}" in triangle
    print("Final: cumulative mathematical and TikZ fixes from rounds 1–5 preserved: OK")


def audit_qa_gates():
    workflow = source("qa/verify_whole_book.py")
    assert "EXERCISES = {1:28,2:30,3:38,4:31,5:28,6:11,7:16,8:30,9:36}" in workflow
    for n in ("verify_ch01_ch02_editorial.py",
              "verify_ch03_ch04_editorial.py", "verify_ch05_ch06_editorial.py",
              "verify_ch07_ch08_editorial.py", "verify_ch09_editorial.py"):
        assert (BOOK / "qa" / n).is_file(), n
    print("Final: all prior five independent editorial QA scripts exist: OK")


if __name__ == "__main__":
    audit_complete_includes_and_count()
    audit_draft_markers()
    audit_six_rounds_mathematical_corrections()
    audit_qa_gates()
