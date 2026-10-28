#!/usr/bin/env python3
"""第8轮：第1章图1.1.2、图1.1.3与立方差数表静态/独立计数核验。

只读仓库现有源文件；不生成PDF、ZIP或其他文件。
--source-pdf可选，核对原著PDF物理18、19页的图号。
TikZ计数与图文引用通过不代表原著全部透视图逐线复原或整书XeLaTeX通过。
"""
from __future__ import annotations
from collections import Counter
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
CH = ROOT/"chapters/01-main.tex"
FILES = {
    "fig:ch01-example-block-levels":"figures/ch01-figure-1-1-2.tex",
    "fig:ch01-cube-difference-arrays":"figures/ch01-figure-1-1-3.tex",
}

def verify_source() -> None:
    chapter = CH.read_text(encoding="utf-8").split("% --- source: 01-inhabitants.tex ---", 1)[0]
    for label, name in FILES.items():
        tex = (ROOT/name).read_text(encoding="utf-8")
        assert tex.count(r"\begin{figure}") == tex.count(r"\end{figure}") == 1, name
        assert tex.count(r"\begin{tikzpicture}") == tex.count(r"\end{tikzpicture}") == 1, name
        assert tex.count(r"\label{"+label+"}") == 1, name
        assert chapter.count(r"\input{"+name+"}") == 1, name
        assert chapter.count(r"\ref{"+label+"}") == 1, name
        assert "TODO" not in tex
    rows=[line.strip() for line in chapter.splitlines() if "$(n+1)^3-n^3$" in line]
    assert rows==[r"$(n+1)^3-n^3$&7&19&37&61&91&127&\\"], rows
    assert "1697&19" not in chapter
    print("PASS: no corrupted cube-difference row; two TikZ figures wired once each")

def verify_block_layers() -> None:
    rows=[]
    for r in range(7):
        depth=min(r,6-r)
        end=4*depth
        row=[7-min(j,end-j) for j in range(end+1)]
        rows.append(row)
    assert [len(row) for row in rows]==[1,5,9,13,9,5,1]
    assert ["".join(str(x) for x in row) for row in rows]==[
        "7","76567","765434567","7654321234567",
        "765434567","76567","7"]
    assert Counter(x for row in rows for x in row)=={
        1:1,2:2,3:4,4:6,5:8,6:10,7:12}
    assert sum(len(row) for row in rows)==43
    counts=[sum(x<=n for row in rows for x in row) for n in range(1,8)]
    assert counts==[1,3,7,13,21,31,43],counts
    assert all(counts[n-1]==n*(n-1)+1 for n in range(1,8))
    assert sum(n*(n-1)+1 for n in range(1,25))==4624
    fig=(ROOT/FILES["fig:ch01-example-block-levels"]).read_text(encoding="utf-8")
    for mark in ("{0,...,6}", "4*\\depthcount", "7-min(\\colidx,\\lastpos-\\colidx)"):
        assert mark in fig,mark
    print("PASS: seven rows 43 cells; 1,3,7,13,21,31,43 blocks; 24 layers=4624")

def verify_cube_differences() -> None:
    differences=[(n+1)**3-n**3 for n in range(1,7)]
    assert differences==[7,19,37,61,91,127]
    for n in range(1,40):
        T=n*(n+1)//2
        assert (n+1)**3-n**3==1+6*T
    fig=(ROOT/FILES["fig:ch01-cube-difference-arrays"]).read_text(encoding="utf-8")
    for mark in ("1/-4.65/7","2/0/19","3/4.65/37","{0,...,5}"):
        assert mark in fig,mark
    print("PASS: consecutive cubes and 6 triangular dot arrays verified")

def verify_original(path:Path)->None:
    import fitz
    with fitz.open(str(path)) as original:
        assert len(original)>=19
        assert "Figure 1.1.2" in original[17].get_text()
        assert "Figure 1.1.3" in original[18].get_text()
        assert "Table 1.2" in original[18].get_text()
    print("PASS: original figure numbers and table on physical PDF pages 18 and 19")

def main()->None:
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-pdf",type=Path)
    args=parser.parse_args()
    verify_source()
    verify_block_layers()
    verify_cube_differences()
    if args.source_pdf is not None:
        verify_original(args.source_pdf)

if __name__=="__main__":
    main()
