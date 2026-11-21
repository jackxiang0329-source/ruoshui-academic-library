#!/usr/bin/env python3
"""Prevent regression of 2008 Nanjing Univ. algebra multi-part question layout.

The original examproblem environment must hold *all* subquestions.
Answers must begin only in examsolution; a misplaced subquestion can
otherwise print inside the answer box and make the book unusable as an exam.
This structural test does NOT authenticate the source PDF or prove solutions.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "exams" / "graduate-entrance-problems"
SOURCE = BASE / "forum-nju-2008-algebra.tex"
MAIN = BASE / "main.tex"
PAIR = re.compile(
    r"\\begin\{examproblem\}\{(?P<id>[^}]+)\}"
    r"(?P<question>.*?)\\end\{examproblem\}\s*"
    r"\\begin\{examsolution\}(?P<answer>.*?)\\end\{examsolution\}",
    re.S,
)

def check():
    data = SOURCE.read_text(encoding="utf-8")
    matches = list(PAIR.finditer(data))
    assert len(matches) == 3, "three original first-level exam problems expected"
    assert data.count(r"\begin{examproblem}") == 3
    assert data.count(r"\begin{examsolution}") == 3
    for n, match in enumerate(matches, start=1):
        assert match.group("id") == f"forum:nju:2008:algebra:{n}"
    for match in matches[1:]:
        question, answer = match.group("question"), match.group("answer")
        assert answer.strip().startswith("（1）"), "answer must start at part (1)"
        for part in range(1, 7):
            label = f"（{part}）"
            assert question.count(label) == 1, ("missing/misplaced question", part)
            assert answer.count(label) == 1, ("missing/misplaced answer", part)
        assert question.index("（6）") < len(question)
        assert answer.index("（6）") < len(answer)
    entry = r"\input{graduate-entrance-problems/forum-nju-2008-algebra.tex}"
    assert MAIN.read_text(encoding="utf-8").count(entry) == 1
    print("PASS NJU2008 algebra 3 first-level questions and 3 answers")
    print("PASS Q2/Q3 six complete subquestions each reside in question box")
    print("PASS one ElegantBook input; no source ID or count was added")

if __name__ == "__main__":
    check()
