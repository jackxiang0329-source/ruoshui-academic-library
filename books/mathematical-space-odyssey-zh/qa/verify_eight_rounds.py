#!/usr/bin/env python3
"""Eight-round read-only structural review. Never writes files."""
from pathlib import Path
import re
from math import sqrt, pi
from merged_challenges import read_challenge
from merged_solutions import read_solution
from merged_backmatter import archive_section, verify_archive
ROOT=Path(__file__).resolve().parents[1]
def read(p):
    x=ROOT/p
    assert x.is_file(), p
    return x.read_text(encoding="utf-8")
def review():
    chapters=[1,2,3,4,5,6,7,8,9,10]
    full=read("chapters/01-main.tex")
    intro_mark="% --- source: 01-introduction.tex ---\n"
    inhabitants_mark="% --- source: 01-inhabitants.tex ---\n"
    assert full.startswith(intro_mark)
    assert full.count(inhabitants_mark)==1
    intro,inhabitants=full[len(intro_mark):].split(inhabitants_mark)
    assert intro.count(r"\begin{example}[")==10
    assert intro.count(r"\end{example}")==10
    assert "公元2—4世纪" in inhabitants
    print("11/18 PASS: first chapter")
    for n in range(2,11):
        p=list((ROOT/"chapters").glob(f"{n:02d}-*.tex"))
        assert p and all(x.read_text(encoding="utf-8").strip() for x in p)
        if n in (2,4,6,8,10): print(f"{n//2+11}/18 PASS: chapters through {n}")
    # Prevent Markdown-only formatting from silently appearing as literal asterisks in PDF.
    # Test both sides of the detector so a broken regex cannot reject ordinary TeX.
    markdown_bold=re.compile(r"\*\*[^\n*]{1,200}\*\*")
    assert markdown_bold.search("**突出显示**")
    assert not markdown_bold.search(r"\textbf{突出显示} 与普通中文正文")
    source_paths=[*(f"chapters/{i:02d}-main.tex" for i in chapters),
                  *(f"solutions/solutions-{i:02d}.tex" for i in (1,6))]
    figure_inputs=re.compile(r"\\input\s*\{(figures/[^{}]+)\}")
    assert figure_inputs.findall(r"\input{figures/test-fixture.tex}") == ["figures/test-fixture.tex"]
    figure_references=0
    for source_path in source_paths:
        source=read(source_path)
        assert not markdown_bold.search(source), source_path
        for figure_path in figure_inputs.findall(source):
            relative=Path(figure_path)
            assert ".." not in relative.parts and relative.parts[0] == "figures", (source_path, figure_path)
            assert (ROOT/relative).is_file(), (source_path, figure_path)
            figure_references+=1
    assert figure_references, "missing chapter figure dependencies"
    ch5=read("chapters/05-main.tex")
    assert r"\textbf{答案是 $19$ 个。}" in ch5
    assert r"\textbf{祖暅原理（截面积成定比形式）。}" in ch5
    print(f"PASS: 12 TeX units without Markdown bold; {figure_references} nested figure inputs present")
    expected=[11,13,13,10,18,10,9,9,17,19]
    for i,n in enumerate(expected,1):
        q=read_challenge(ROOT,i)
        a=read_solution(ROOT,i)
        qq=[int(x) for x in re.findall(r"\\item\[\\textbf\{"+str(i)+r"\.(\d+)\.\}\]",q)]
        aa=[int(x) for x in re.findall(r"\\noindent\\textbf\{"+str(i)+r"\.(\d+)\.",a)]
        assert qq==aa==list(range(1,n+1)),i
    print("17/18 PASS: 129 numbered challenges and solutions")
    main=read("main.tex")
    inputs=re.findall(r"\\input\{([^}]+)\}",main)
    assert len(inputs)==15  # ten chapter, two solution, three other inputs
    assert all((ROOT/x).is_file() for x in inputs)
    verify_archive()
    references=archive_section("backmatter/references.tex")
    indices=archive_section("backmatter/index.tex")
    assert references.count(r"\BackRef{")==88
    assert indices.count(r"\Idx{")+indices.count(r"\IdxSub{")==390
    print("18/18 PASS: main dependencies, 88 references and 390 ORIGINAL-page index entries")
    print("OUTSTANDING: original-image fidelity, Chinese index pagination and actual XeLaTeX/PDF inspection")
if __name__=="__main__": review()
