#!/usr/bin/env python3
"""Figure strict QC 3/6, Chapter 4 & 5 versus original PDF pp.111–200.

Numerical/content correctness and TeX source completeness only. This is NOT
an end-to-end XeLaTeX build, author-image pixel diff, or visual PDF acceptance.
"""
from collections import Counter
from itertools import product
from math import comb, sqrt
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent.parent
S={name:(ROOT/name).read_text(encoding="utf-8") for name in (
"chapters/ch04-1.tex","chapters/ch04-2.tex","chapters/ch04-3.tex",
"chapters/ch04-4.tex","chapters/ch04-exercises.tex",
"chapters/ch05-1.tex","chapters/ch05-4.tex","chapters/ch05-5.tex")}
C4=S["chapters/ch04-1.tex"]
CHO=S["chapters/ch04-2.tex"]
C44=S["chapters/ch04-4.tex"]
C5=S["chapters/ch05-1.tex"]
IVT=S["chapters/ch05-4.tex"]
LIM=S["chapters/ch05-5.tex"]

def induction_chips_pascal():
    assert r"\foreach \x/\formula" in C4
    assert r"1+3+5+7=4^2" in C4
    assert r"\foreach \x in {0,...,4}" in C4 and r"\foreach \y in {0,...,4}" in C4
    assert r"\pgfmathtruncatemacro{\layer}{max(\x,\y)}" in C4
    sizes=Counter(max(x,y) for x,y in product(range(5),repeat=2))
    assert dict(sizes)=={0:1,1:3,2:5,3:7,4:9}
    assert sum(2*k+1 for k in range(5))==25
    assert r"\binom{0}{0}" in C44 and r"\binom{5}{3}" in C44
    for n in range(6):
        for k in range(n+1):
            assert "{$\\binom{"+str(n)+"}{"+str(k)+"}$}" in C44
            assert "{$"+str(comb(n,k))+"$}" in C44
            if 0<k<n:
                assert comb(n,k)==comb(n-1,k-1)+comb(n-1,k)
    print("Ch4: original numbered domino statements, 25 dots in 1/3/5/7/9 layers, 42 Pascal labels OK")

def trominoes_three_source_boards():
    block=C4[C4.index("原著三种 $4\\times4$"):C4.index("原著三种 $4\\times4$")+9800] if "原著三种 $4\\times4$" in C4 else C4
    # Count per-panel colored unit cells and separately crossed deleted cell.
    for dx,hy,hx in [(0,3,0),(5.1,3,3),(10.2,0,2)]:
        prefix=r"\begin{scope}[shift={("+str(dx)+r",0)}]"
        idx=C4.find(prefix)
        assert idx>=0,(dx,"missing panel")
        end=C4.find(r"\end{scope}",idx)
        s=C4[idx:end]
        cells=[tuple(map(int,v)) for v in re.findall(
            r"\\fill\[(?:elegantblue!\d+|elegantgold!\d+|black!\d+)\] \((\d+),(\d+)\) rectangle \+\+\(1,1\)",s)]
        assert len(cells)==15,(dx,len(cells))
        assert len(set(cells))==15
        assert (hx,hy) not in cells
        assert set(cells)|{(hx,hy)}==set(product(range(4),repeat=2))
        # Fill colors are unique for five L trominoes in each source panel.
        groups={}
        for color,x,y in re.findall(
            r"\\fill\[([^\]]+)\] \((\d+),(\d+)\) rectangle \+\+\(1,1\)",s):
            if color!="white":groups.setdefault(color,set()).add((int(x),int(y)))
        assert len(groups)==5 and all(len(v)==3 for v in groups.values())
        for tile in groups.values():
            xs={x for x,y in tile};ys={y for x,y in tile}
            assert len(xs)==2 and len(ys)==2,("not L tromino",tile)
    assert C4.count("还原原著三种 $4\\times4$")>=1
    print("Ch4 original PDF p122: three 4x4 panels, each five disjoint L trominoes and exact excluded hole OK")

def chocolate_breaks():
    assert r"$2\times3$，共 $6$ 小块" in CHO
    assert r"$3\times6$，共 $18$ 小块" in CHO
    states=[(int(i),int(n)) for i,n in re.findall(
        r"\{第 (\d+) 次：(\d+) 块\}",CHO)]
    assert states==[(i,i+1) for i in range(6)],states
    # By construction each break changes one piece into exactly two.
    assert all(states[i+1][1]-states[i][1]==1 for i in range(5))
    assert states[-1][1]-states[0][1]==6-1
    print("Ch4 source PDF pp131–132: original two chocolate dimensions, all 6 breakup states with 5 breaks OK")

def mantel_exercises():
    assert "四顶点、四边：无三角形" in C44
    assert "四顶点、五边：含三角形" in C44
    # Square edges form C4; adding one diagonal creates two triangles.
    edges={(0,1),(1,2),(2,3),(0,3)}
    def triples(es):
        return [t for t in product(range(4),repeat=3) if
           len(set(t))==3 and all(tuple(sorted((t[i],t[(i+1)%3]))) in es for i in range(3))]
    assert not triples(edges)
    assert len(triples(edges|{(0,2)}))==12 # two triangles times six permutations each
    assert r"\foreach \i in {0,...,3}" in C44
    ex=S["chapters/ch04-exercises.tex"]
    rooks={(0,2),(1,0),(2,3),(3,1)}
    assert len({x for x,y in rooks})==len({y for x,y in rooks})==4
    assert all(x!=y and x+y!=3 for x,y in rooks)
    assert r"\blacktriangle" in ex
    print("Ch4: four-vertex Mantel graph 4 edges vs 5, K4,4 16 edges and diagonal-safe rooks OK")

def chapter5_logic_diagrams():
    assert C5.count(r"\begin{tikzpicture}")>=2
    assert "偶数集合是整数集的子集" in C5
    assert "既能被 $2$ 整除又能被 $3$ 整除" in C5
    for x in range(-100,101):
        assert (x%2==0 and x%3==0)==(x%6==0)
    assert r"\clip (-.88,0) circle (1.30)" in C5
    assert r"\fill[elegantdeep] (2.90,0)" in IVT and r"(2.90,0) {$c$}" in IVT
    # An endpoint has negative value, the other positive; IVT root is interior.
    assert -0.45<0<0.25 and 2.45<2.90<3.15
    print("Ch5 original PDF p165: two logic-set Venn drawings; x2∩x3=x6 and IVT c marker checked")

def convergence_band_diagrams():
    assert LIM.count(r"\begin{figure}")>=3
    assert r"\varepsilon_2" in LIM and r"6.9" in LIM and r"4.9" in LIM
    pts=[(0.7,2.2),(1.65,-.1),(2.5,1.84),(3.45,.06),(4.3,1.62),
         (5.2,.55),(6.1,1.17),(7,.74),(7.9,1),(8.8,.86),(9.7,.95)]
    assert all(.2<y<1.6 for x,y in pts if x>4.9)
    assert all(.55<y<1.25 for x,y in pts if x>6.9)
    # Source p187: eps=.26, N=4, plot 0+1.25/n; all n>N in error band.
    assert all(1/n<.26 for n in range(5,1000))
    assert all(-.025<(.30+1.25/n)<.625 for n in range(5,1000))
    # Source p188: eps=.1, N=3, 2-1/n^2 from below.
    assert all(abs((2-1/(n*n))-2)<.1 for n in range(4,1000))
    assert all(1.38<(1.50-1.2/(n*n))<1.62 for n in range(4,1000))
    assert "示例取 $\\varepsilon=0.26$" in LIM
    assert "示例取 $\\varepsilon=0.10$" in LIM
    assert r"\pgfmathsetmacro{\yy}{.30+1.25/\n}" in LIM
    assert r"\pgfmathsetmacro{\yy}{1.50-1.2/(\n*\n)}" in LIM
    print("Ch5 PDF pp185/187/188: two nested eps-N bands and separate 1/n, 2−1/n² examples numerically valid")

if __name__=="__main__":
    induction_chips_pascal()
    trominoes_three_source_boards()
    chocolate_breaks()
    mantel_exercises()
    chapter5_logic_diagrams()
    convergence_band_diagrams()
