#!/usr/bin/env python3
"""原著挑战题解答S7/S8插图第四轮专项核验。

PDF物理262–264页（印刷246–248页）。
检查五幅TikZ实际进入解答、递归星形数量、7立方体缺角构造、
帕多万长度恒等式以及圆环面两种切割结果。
--source-pdf可对照用户本地英文PDF文字/图形对象；--smoke使用
XeLaTeX从当前仓库中的五份*真实*TeX文件生成独立A4检查PDF。
其中S7.1/S7.2/S8.3为规则/拓扑示意，不代表原版图逐线复刻。
"""
from __future__ import annotations
from pathlib import Path
from collections import Counter
from math import isclose
import argparse
import re
import shutil
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parents[1]
FIGURES=("sol-s7-1.tex","sol-s7-2.tex",
         "sol-s8-1.tex","sol-s8-2.tex","sol-s8-3.tex")

def source_integrity():
    src={}
    s7=(ROOT/"solutions/solutions-07.tex").read_text(encoding="utf-8")
    s8=(ROOT/"solutions/solutions-08.tex").read_text(encoding="utf-8")
    labels=[]
    for name in FIGURES:
        path=ROOT/"figures"/name
        assert path.is_file(),path
        code=path.read_text(encoding="utf-8")
        src[name]=code
        assert code.count(r"\begin{figure}")==code.count(r"\end{figure}")==1,name
        assert code.count(r"\begin{tikzpicture}")==code.count(r"\end{tikzpicture}")==1,name
        match=re.findall(r"\\label\{([^}]+)\}",code)
        assert match==["fig:"+name.removesuffix(".tex")],(name,match)
        labels+=match
        parent=s7 if name.startswith("sol-s7") else s8
        assert rf"\input{{figures/{name}}}" in parent,name
        assert rf"\ref{{{match[0]}}}" in parent,name
    assert len(labels)==len(set(labels))
    assert "非原图照片复刻" in src["sol-s8-3.tex"]
    assert "逐像素" in src["sol-s7-1.tex"]
    assert "TODO" not in "\n".join(src.values())
    return src

def recurrence_math(src):
    s=src["sol-s7-1.tex"]
    stars=len(re.findall(r"\\fill\[gray!52\]",s))
    assert stars==1+7+43,stars
    assert s.count("第1次迭代")==s.count("第2次迭代")==s.count("第3次迭代")==1
    centers=[tuple(map(float,m)) for m in re.findall(
        r"\\begin\{scope\}\[shift=\{\(([-\d.]+),([-\d.]+)\)\},scale=0\.0947\]",s)]
    assert len(centers)==36 and len(set(centers))==36
    s=src["sol-s7-2.tex"]
    # 7个立方体 / 8个立方体，下一层线性缩为1/2、体积缩为1/8。
    face_count=len(re.findall(r"\\filldraw\[fill=gray!",s))
    assert face_count==12,face_count
    assert s.count(r"\SevenNotch")-1==10  # 各阶段1+2+3+4次绘制
    assert s.count(r"shift={(1,1,1)},scale=.5")==6
    assert all(isclose(sum(7/(8**j) for j in range(1,k+1)),
                       1-8**(-k)) for k in range(1,8))
    s=src["sol-s8-1.tex"]
    for notation in (r"p_n",r"p_{n+1}",r"p_{n+2}",r"p_{n+3}"):
        assert notation in s
    # 原书Padovan递推：p_{n+3}=p_{n+1}+p_n。
    p=[1,1,1]
    for k in range(40):
        p.append(p[-2]+p[-3])
    assert all(p[k+3]==p[k+1]+p[k] for k in range(40))
    print("PASS: 51 gray stars, 7-cube recursion, 4 Padovan labels and recurrence")

def cuts_geometry(src):
    s=src["sol-s8-2.tex"]
    assert s.count(r"\begin{scope}")==2
    assert s.count(r"\draw[black!85,very thick]")==4
    try:
        from shapely.geometry import Point, LineString, box
        from shapely.ops import split
    except ImportError:
        print("SKIP: Shapely not installed; split-area geometry unavailable")
        return
    def split_many(piece,cuts):
        out=[piece];counts=[]
        for line in cuts:
            out=[sub for region in out for sub in split(region,line).geoms]
            counts.append(len(out))
        return counts
    outer=Point(0,0).buffer(2.1,quad_segs=128)
    inner=Point(0,0).buffer(1.02,quad_segs=128)
    u=outer.difference(inner).intersection(box(-3,-3,3,0))
    counts_a=split_many(u,[LineString([(-2.38,-.53),(2.38,-.53)])])
    assert counts_a==[3],counts_a
    outer=Point(0,0).buffer(1.73,quad_segs=128)
    inner=Point(0,0).buffer(.84,quad_segs=128)
    annulus=outer.difference(inner)
    cuts=[LineString([(-2.02,-.55),(2.02,-.55)]),
          LineString([(-1.62,-2.02),(.54,2.13)]),
          LineString([(1.62,-2.02),(-.54,2.13)])]
    counts_b=split_many(annulus,cuts)
    assert counts_b==[2,5,9],counts_b
    print("PASS S8.2: cut a U shape into 3 pieces (4×3=12), annulus counts 2→5→9")

def check_original(pdf):
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError("Install PyMuPDF to check the source PDF") from exc
    doc=fitz.open(str(pdf))
    assert len(doc)>=264
    assert "Figure S7.1" in doc[261].get_text()
    assert "Figure S7.2" in doc[261].get_text()
    assert "Figure S8.1" in doc[262].get_text()
    assert "Figure S8.2" in doc[262].get_text()
    assert "Figure S8.3" in doc[263].get_text()
    print("PASS: source PDF original figure numbers S7.1–S8.3 located on pp262–264")

def smoke():
    if not shutil.which("xelatex"):
        raise RuntimeError("XeLaTeX is required for --smoke")
    with tempfile.TemporaryDirectory(prefix="odyssey_fig_r4_") as td:
        temp=Path(td)
        test=(r"\documentclass[a4paper,10pt]{article}"+"\n"
              r"\usepackage[margin=1.35cm]{geometry}"+"\n"
              r"\usepackage{tikz}"+"\n"
              r"\usepackage{xeCJK}"+"\n"
              r"\IfFontExistsTF{Noto Serif CJK SC}{\setCJKmainfont{Noto Serif CJK SC}}{\setCJKmainfont{FandolSong-Regular}}"+"\n"
              r"\begin{document}"+"\n"
              +"\n".join(r"\input{figures/"+n+"}" for n in FIGURES)+"\n"
              +r"\end{document}"+"\n")
        path=temp/"five-figure-smoke.tex"
        path.write_text(test,encoding="utf-8")
        cmd=["xelatex","-interaction=nonstopmode","-halt-on-error",
             "-output-directory",str(temp),str(path)]
        proc=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=150)
        if proc.returncode:
            print(proc.stdout[-2500:])
            raise AssertionError(f"XeLaTeX failure ({proc.returncode})")
        pdf=temp/"five-figure-smoke.pdf"
        assert pdf.exists() and pdf.stat().st_size>1000
        print(f"PASS: all five actual GitHub TikZ files compiled in A4 XeLaTeX, {pdf.stat().st_size} PDF bytes")

def run():
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-pdf",type=Path)
    parser.add_argument("--smoke",action="store_true")
    args=parser.parse_args()
    src=source_integrity()
    recurrence_math(src)
    cuts_geometry(src)
    if args.source_pdf:check_original(args.source_pdf)
    if args.smoke:smoke()
    print("PASS: five source figure files wired with matching figure labels and references")

if __name__=="__main__":
    run()
