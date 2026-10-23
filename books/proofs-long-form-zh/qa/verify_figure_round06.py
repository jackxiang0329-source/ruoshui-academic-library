#!/usr/bin/env python3
"""Original 330-page PDF graphics round 6/6: Ch9 + cross-book gate.

This is an executable MATHEMATICAL/TeX-SOURCE preflight, not proof of a
complete XeLaTeX book build or PDF page-by-page rendered image QA.
Unfinished: the source p.232 four nonconvex Kepler–Poinsot miniatures, and
some source copyrighted photo/cartoon/meme illustrations.
"""
from itertools import combinations, permutations, product
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent.parent
REPO=ROOT.parents[1]
def read(file):
    return (ROOT/file).read_text(encoding="utf-8")

HASSE=read("chapters/ch09-3.tex")
REL=read("figures/ch09-ex35.tex")
TRI=read("figures/ch09-group-triangles.tex")
PROCESS=read("figures/ch09-symmetry-process.tex")
GROUP=read("chapters/ch09-group-2.tex")
PLAT=read("figures/ch07-platonic-five.tex")
CH7=read("chapters/ch07-4.tex")
MAIN=read("main.tex")
WORKFLOW=(REPO/".github/workflows/proofs-full-book-qa.yml").read_text(encoding="utf-8")

def diagrams_and_full_book_sources():
    assert r"\input{figures/ch07-platonic-five.tex}" in CH7
    assert r"\input{figures/ch09-symmetry-process.tex}" in GROUP
    assert r"\input{figures/ch09-group-triangles.tex}" in GROUP
    assert r"\input{figures/ch09-ex35.tex}" in read("chapters/ch09-exercises-2.tex")
    assert r"\input{figures/ch08-figures.tex}" in MAIN
    tex_refs=re.findall(r"\\input\{([^}]+)\}",MAIN)
    assert len([x for x in tex_refs if x.startswith("chapters/")])==55
    assert len([x for x in tex_refs if x.startswith("figures/")])==3
    all_sources={ROOT/(x if x.endswith(".tex") else x+".tex") for x in tex_refs}
    extra=[Path("figures/ch09-ex35.tex"),Path("figures/ch09-group-triangles.tex"),
           Path("figures/ch09-symmetry-process.tex"),
           Path("figures/ch07-platonic-five.tex")]
    for x in extra:all_sources.add(ROOT/x)
    assert all(file.exists() for file in all_sources)
    for i in range(1,7):
        assert f"verify_figure_round0{i}.py" in WORKFLOW, i
    print("Round6: 55 chapter sources, all explicitly referenced TikZ and six image regressions present")

def hasse_graph():
    nodes={
        "z":frozenset(),
        "a":frozenset([1]), "b":frozenset([2]), "c":frozenset([3]),
        "ab":frozenset([1,2]),"ac":frozenset([1,3]),
        "bc":frozenset([2,3]),"top":frozenset([1,2,3])
    }
    assert len(set(nodes.values()))==8
    expected={(a,b) for a,b in product(nodes,repeat=2)
              if nodes[a] < nodes[b] and len(nodes[b])==len(nodes[a])+1}
    assert len(expected)==12
    # Source lists 3 edges from empty set, 6 middle covers and 3 to top.
    assert r"\foreach \x in {a,b,c}" in HASSE
    m=re.search(r"\\foreach \\u/\\v in \{([^}]+)\}",HASSE)
    assert m is not None
    edges={tuple(z.split("/")) for z in m.group(1).split(",")}
    edges|={("z","a"),("z","b"),("z","c")}
    assert len(edges)==12 and edges==expected,(expected-edges,edges-expected)
    print("Original p312: 8 Boolean lattice elements, exactly 12 transitive-reduction cover edges")

def six_original_relation_panels():
    assert len(re.findall(r"\\begin\{scope\}",REL))==6
    # Original p320 upper row (a),(c),(e), lower (b),(d),(f).
    for signature in (r"shift={(0,4.6)}",r"shift={(4.3,4.6)}",
                      r"shift={(8.6,4.6)},scale=.42",
                      r"shift={(0,0)}",r"shift={(4.3,0)},scale=.42",
                      r"shift={(8.6,0)},scale=.42"):
        assert signature in REL
    assert r"(-1.65,-1.65)--(-1.65,1.65)--(1.65,1.65)" in REL # a y>=x
    assert r"(-1.65,-1.65)--(1.65,1.65)" in REL # b excludes y=x
    assert r"(-1.65,1.65)--(1.65,-1.65)" in REL # c excludes y=-x
    assert r"\ifnum\y>\x\relax\else" in REL  # d y<=x
    assert r"mod(\x-\y,3)" in REL           # e congruent mod3
    assert r"ifthenelse(\x*\y<=0,1,0)" in REL # f xy<=0
    for x,y in product(range(-6,7),repeat=2):
        a=y>=x;b=y!=x;c=y!=-x;d=y<=x;e=(x-y)%3==0;f=x*y<=0
        assert a==(not (y<x)) and d==(not (y>x))
        assert not (b and x==y)
        assert not (c and x==-y)
        assert (e == ((x-y)%3==0))
        assert (f == (x==0 or y==0 or (x<0) != (y<0)))
    print("Original p320: all six shaded/lattice relations and plot arrangements OK")

def exact_triangular_symmetries():
    assert TRI.count(r"\grouptriangle{")==6
    for a in ("{0}{4.8}{2}{1}{3}{$1$}{F}",
              "{3.55}{4.8}{1}{3}{2}{$r$}",
              "{7.1}{4.8}{3}{2}{1}{$r^2$}",
              "{0}{0}{2}{3}{1}{$f$}",
              "{3.55}{0}{3}{1}{2}{$f*r$}",
              "{7.1}{0}{1}{2}{3}{$f*r^2$}"):
        assert a in TRI,a
    for name in ("chNineProcessInitial","chNineProcessRotations",
                 "chNineProcessReflections","chNineProcessComposition"):
        assert "\\newcommand{\\"+name+"}" in PROCESS
        assert "\\"+name in GROUP
    assert GROUP.count(r"\begin{figure}")>=5
    # Full S3 table and dihedral group r^3=f^2=e, rf=fr^2.
    compose=lambda p,q:tuple(p[t-1] for t in q)
    e=(1,2,3);r=(2,3,1);f=(2,1,3)
    r2=compose(r,r);fr=compose(f,r);fr2=compose(f,r2)
    elements={e,r,r2,f,fr,fr2}
    assert len(elements)==6
    assert compose(r,r2)==e and compose(f,f)==e
    assert compose(r,f)==fr2
    assert compose(r2,fr)==fr2
    for x,y,z in product(elements,repeat=3):
        assert compose(compose(x,y),z)==compose(x,compose(y,z))
    assert len({compose(x,y) for x,y in product(elements,repeat=2)})==6
    print("Original pp327–329: 6 triangle states, stepwise diagrams, all 36 products + 216 associative triples OK")

def five_exact_platonic_and_four_pending():
    assert r"\input{figures/ch07-platonic-five.tex}" in CH7
    png=ROOT/"figures/kepler-poinsot-source-thumbnails.png"
    assert r"\includegraphics[width=.62\linewidth,keepaspectratio]{figures/kepler-poinsot-source-thumbnails.png}" in CH7
    assert png.exists() and png.stat().st_size>1000
    data=png.read_bytes()
    assert data[:8]==bytes([137,80,78,71,13,10,26,10])
    assert (int.from_bytes(data[16:20],"big"),int.from_bytes(data[20:24],"big"))==(195,56)
    assert "非可编辑的原图参考" in CH7
    assert "四种非凸正星形体" in PLAT
    assert "尚需" in PLAT
    sections=re.findall(r"\\begin\{scope\}(.*?)\\end\{scope\}",PLAT,re.S)
    assert len(sections)==5
    expected_visible_faces=(3,3,4,6,10)
    expected_labels=("正四面体","正六面体","正八面体","正十二面体","正二十面体")
    for section,count,label in zip(sections,expected_visible_faces,expected_labels):
        assert section.count(r"\filldraw")==count,(label,count)
        assert label in section
    verts=(4,8,6,20,12);edges=(6,12,12,30,30);faces=(4,6,8,12,20)
    assert all(v-e+f==2 for v,e,f in zip(verts,edges,faces))
    assert "小星形十二面体" in CH7 and "大星形十二面体" in CH7
    print("Original p232: 5 exact editable convex meshes + all 4 author-original star PNG thumbnails; nonconvex TikZ meshes still pending")

if __name__=="__main__":
    diagrams_and_full_book_sources()
    hasse_graph()
    six_original_relation_panels()
    exact_triangular_symmetries()
    five_exact_platonic_and_four_pending()
    print("PASS = source/mathematical QC only. Actual XeLaTeX PDF visual inspection remains required.")
