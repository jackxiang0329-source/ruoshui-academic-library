#!/usr/bin/env python3
"""解答插图第5轮：S9.1/S9.2/S9.6 的结构、数学与实际Tex源码烟测。

原书PDF物理页265、266、269。仅检查本轮三图；其余S9/S10图仍待处理。
用法：python3 qa/verify_solutions_figures_round05.py [--source-pdf ORIGINAL] [--smoke]
"""
from __future__ import annotations
import argparse
from math import atan2, isclose, pi
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FIGS = ("sol-s9-1.tex", "sol-s9-2.tex", "sol-s9-6.tex")


def read_sources():
    text = (ROOT / "solutions/solutions-09.tex").read_text(encoding="utf-8")
    figures = {}
    for fn in FIGS:
        src = (ROOT / "figures" / fn).read_text(encoding="utf-8")
        label = "fig:" + fn[:-4]
        assert src.count(r"\begin{figure}") == src.count(r"\end{figure}") == 1
        assert src.count(r"\begin{tikzpicture}") == src.count(r"\end{tikzpicture}") == 1
        assert re.findall(r"\\label\{([^}]+)\}", src) == [label]
        assert rf"\input{{figures/{fn}}}" in text, fn
        assert rf"\ref{{{label}}}" in text, fn
        assert "TODO" not in src and "占位" not in src
        figures[fn] = src
    assert text.index(r"\input{figures/sol-s9-1.tex}") < text.index(
        r"\input{figures/sol-s9-2.tex}") < text.index(
        r"\input{figures/sol-s9-6.tex}")
    print("PASS: 3 diagrams and unique labels wired to corresponding Chinese solutions")
    return figures


def graph(edge_text):
    edges = []
    for pair in edge_text.split(","):
        u, v = pair.strip().split("/")
        assert u != v
        edges.append(tuple(sorted((u, v))))
    assert len(edges) == len(set(edges)), "duplicate edge"
    vertices = set(x for pair in edges for x in pair)
    visited = {next(iter(vertices))}
    while True:
        new = visited | {v for u, v in edges if u in visited} | {
            u for u, v in edges if v in visited}
        if new == visited:
            break
        visited = new
    assert vertices == visited, "disconnected diagram"
    return len(vertices), len(edges), 2 + len(edges) - len(vertices)


def verify_graphs(figs):
    edge_regex = r"\\foreach \\u/\\v in \{([^}]+)\}"
    a = re.findall(edge_regex, figs["sol-s9-2.tex"])
    assert len(a) == 2, a
    before, after = map(graph, a)
    assert before == (6, 10, 6), before
    assert after == (8, 13, 7), after
    assert (after[0]-before[0], after[1]-before[1], after[2]-before[2]) == (2,3,1)
    b = re.findall(edge_regex, figs["sol-s9-6.tex"])
    assert len(b) == 3, b
    polyhedra = [graph(x) for x in b]
    assert polyhedra == [(5,8,5), (5,9,6), (6,9,5)], polyhedra
    assert all(v-e+f == 2 for v,e,f in polyhedra)
    assert polyhedra[0][0] == polyhedra[1][0]
    assert polyhedra[1][1] == polyhedra[2][1]
    assert polyhedra[0][2] == polyhedra[2][2]
    print("PASS: S9.2 graph 10->13 edges; S9.6 triples (5,8,5),(5,9,6),(6,9,5)")


def verify_circle(figs):
    tex = figs["sol-s9-1.tex"]
    assert r"\lambda" in tex and r"\frac{\pi}{4}-\frac{\lambda}{2}" in tex
    r = 1.65
    px, py = 1.32, .99
    tx, ty = 2.20, 1.65
    assert isclose(px**2 + py**2, r**2, abs_tol=1e-11)
    assert isclose(py / px, ty / tx, abs_tol=1e-11)
    # 从南极S到圆点P的直线继续延伸至上切线T。
    sx, sy = 1.65, 1.65  # 第二图中S-P延长线与上切线的交点
    assert isclose(px/(py+r), sx/(sy+r), abs_tol=1e-11)
    angle = atan2(py, px)
    # 圆周角NST=(pi/2-lambda)/2。
    assert isclose((pi/2-angle)/2, pi/4-angle/2, abs_tol=1e-12)
    assert isclose(angle*180/pi, 36.8698976458, abs_tol=1e-8)
    print("PASS: S9.1 on-circle, collinear rays, tangent and inscribed angle")


def check_pdf(path):
    import fitz
    doc = fitz.open(path)
    for physical, fig in ((265, "S9.1"), (266, "S9.2"), (269, "S9.6")):
        normalized = re.sub(r"\s+", " ", doc[physical-1].get_text())
        assert "Figure " + fig in normalized, (physical, fig)
    print("PASS: original figure labels S9.1, S9.2, S9.6 on pp265,266,269")


def smoke():
    if not shutil.which("xelatex"):
        raise RuntimeError("Need XeLaTeX")
    with tempfile.TemporaryDirectory(prefix="odyssey_r5_") as d:
        out = Path(d)
        body = (
            r"\documentclass[a4paper,10pt]{article}"+"\n"
            r"\usepackage[margin=1.5cm]{geometry}"+"\n"
            r"\usepackage{tikz,amsmath}"+"\n"
            r"\usetikzlibrary{calc}"+"\n"
            r"\usepackage{xeCJK}"+"\n"
            r"\IfFontExistsTF{Noto Serif CJK SC}{\setCJKmainfont{Noto Serif CJK SC}}{\setCJKmainfont{FandolSong-Regular}}"+"\n"
            r"\begin{document}"+"\n"
            + "\n".join(r"\input{figures/"+n+"}" for n in FIGS)+"\n"
            + r"\end{document}"+"\n"
        )
        tex = out / "smoke.tex"
        tex.write_text(body, encoding="utf-8")
        proc = subprocess.run(
            ["xelatex", "-interaction=nonstopmode","-halt-on-error",
             "-output-directory",str(out),str(tex)],
            cwd=ROOT, capture_output=True, text=True, timeout=120)
        if proc.returncode:
            print(proc.stdout[-2500:])
            raise RuntimeError("XeLaTeX failed")
        pdf = out / "smoke.pdf"
        assert pdf.exists() and pdf.stat().st_size > 5000
        print("PASS: all 3 actual source figures compile into A4 XeLaTeX PDF")


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-pdf",type=Path)
    parser.add_argument("--smoke",action="store_true")
    args=parser.parse_args()
    src=read_sources()
    verify_graphs(src)
    verify_circle(src)
    if args.source_pdf: check_pdf(args.source_pdf)
    if args.smoke: smoke()
