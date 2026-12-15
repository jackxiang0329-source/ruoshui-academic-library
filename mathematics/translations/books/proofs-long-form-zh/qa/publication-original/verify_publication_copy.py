#!/usr/bin/env python3
"""Publication copy/terminology/layout preflight, not proof of PDF acceptance."""
from collections import Counter
from pathlib import Path
import re

BOOK=Path(__file__).resolve().parent.parent
MAIN=(BOOK/"main.tex").read_text(encoding="utf-8")
SRC=sorted((BOOK/"chapters").glob("ch*.tex"))
def reader_text(s):
    # Remove TeX comments for reader-facing copy only; escaped % is retained.
    return "\n".join(re.split(r"(?<!\\)%",line,maxsplit=1)[0]
                     for line in s.splitlines())
def check():
    assert len(SRC)==55
    assert r"\input{cover/proof-cover.tex}" in MAIN
    assert r"\documentclass[cn,simple]{elegantbook}" in MAIN
    assert r"\geometry{a4paper," in MAIN
    assert r"\linespread{1.20}" in MAIN
    assert r"\setlength{\parindent}{2em}" in MAIN
    assert r"\setlength{\parskip}{0pt}" in MAIN
    assert all(p in MAIN for p in (r"\clubpenalty=10000",r"\widowpenalty=10000"))
    assert r"\newcommand{\scratch}{\par\smallskip\noindent\textbf{分析}\quad}" in MAIN
    cover=(BOOK/"cover/proof-cover.tex").read_text(encoding="utf-8")
    for key in (r"\begin{titlepage}",r"\end{titlepage}",r"\begin{tikzpicture}",
                r"\end{tikzpicture}",r"Proofs: A Long-Form Mathematics Textbook"):
        assert key in cover,key
    assert "TikZ" not in reader_text(cover) or "TikZ" in cover.splitlines()[0]
    body="\n".join(reader_text(p.read_text(encoding="utf-8")) for p in SRC)
    for phrase in ("质检台账","已在质检报告","本轮修订","本轮质检","旧译误",
                   "原译误","在线编译","待校勘","待修订","校勘说明：",
                   "原稿矩阵校勘：","本译稿"):
        assert phrase not in body,phrase
    counts=Counter()
    for f in SRC:
        ch=int(f.name[2:4]);counts[ch]+=f.read_text(encoding="utf-8").count(r"\begin{qexercise}")
    assert counts=={1:28,2:30,3:38,4:31,5:28,6:11,7:16,8:30,9:36},counts
    for f in SRC:
        s=reader_text(f.read_text(encoding="utf-8"))
        assert s.count(r"\begin{qexercise}")==s.count(r"\end{qexercise}"),f
    print("Publication preflight: 55 sources, 248 exercises, 9 chapters, original TikZ cover, Chinese book style, reader-copy residue gate OK")
if __name__=="__main__":
    check()
