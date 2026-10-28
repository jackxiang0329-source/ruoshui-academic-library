#!/usr/bin/env python3
"""Mathematical Tapas I: cross-chapter integrity and verified QA retractions.

--math-only exercises math without a checkout. A passing test is not a full
mathematical or PDF audit.
"""
import argparse
import math
import re
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def check_math():
    # Tapa79: independently verify the missing factor two through
    # convergent harmonic/zeta partial sums. The LaTeX contains
    # the exact generating-function + logarithmic-integral proof.
    harmonic=0.0
    euler_sum=0.0
    zeta3_sum=0.0
    for n in range(1,40001):
        harmonic+=1/n
        euler_sum+=harmonic/(n*n)
        zeta3_sum+=1/(n*n*n)
    assert euler_sum>zeta3_sum
    assert 0<2*zeta3_sum-euler_sum<0.0004

    # Tapa83: original n^(-3) denominator 5140; the correct
    # exponentiated Stirling-log coefficient is exactly -139/51840.
    stirling=F(1,6*12**3)-F(1,360)
    assert stirling==-F(139,51840)
    assert stirling!=-F(139,5140)

    # Tapa95: original asymptotic 3/n² is false. Exact ratio
    # (6/[n(n+1)(2n+1)]) / (3/n³) -> 1.
    for n in (100,1000,10000):
        u=F(6,n*(n+1)*(2*n+1))
        assert u/(F(3,n**3))==F(2*n*n,(n+1)*(2*n+1))
        assert abs(float(u/F(3,n**3))-1)<2/n

    a=[(-1)**n*n for n in range(1,10001)]
    assert len(set(a))==len(a)
    partial=sum(a[n-1]/n**2 for n in range(1,10001))
    assert abs(partial+math.log(2))<0.00011

    p=F(3+4+5,2)
    assert p*(p-3)*(p-4)*(p-5)==36
    assert F(1,4)*6==F(3,2)!=6

    for a,b,c,d in product((F(1,3),F(1),F(2),F(5)),repeat=4):
        ta,tb=a+b,c+d
        theta=a*d+b*c
        rhs=(a*c+b*d-ta*tb/2)**2
        sharper=(a*a+b*b-ta*ta/2)*(c*c+d*d-tb*tb/2)
        original=ta*ta/2*(c*c+d*d-tb*tb/2)
        assert original>=sharper>=rhs
        first_rhs=theta*theta+ta*ta*c*d
        assert theta*ta*tb>=first_rhs
        assert theta*(tb+a*b)*ta>first_rhs

    A=((F(2),F(1)),(F(1),F(2)))
    B=((F(3),F(1)),(F(1),F(3)))
    mul=lambda X,Y:[[sum(X[i][k]*Y[k][j] for k in range(2))
                        for j in range(2)] for i in range(2)]
    assert mul(A,B)==mul(B,A)
    P=mul(A,B)
    for k in range(21):
        t=F(k,20)
        X=[[(1-t)*B[i][j]+t*P[i][j] for j in range(2)]
           for i in range(2)]
        assert X[0][1]==X[1][0]
        assert X[0][0]>0 and X[0][0]*X[1][1]>X[0][1]**2

    r,a,h=F(3),F(1),F(1)
    actual=r*r*h-((a+h)**3-a**3)/3
    printed=r*r*h-h*(h*h+a*h+a*a)/3
    assert actual==F(20,3) and printed==8

    assert all(2*math.pi/(n+2)>1 for n in range(1,5))
    assert all(2*math.pi/(n+2)<1 for n in range(5,30))
    V=lambda n:math.pi**(n/2)/math.gamma(n/2+1)
    assert max(range(1,26),key=V)==5
    assert max(range(1,26),key=lambda n:n*V(n))==7
    print("PASS: Tapas 88,152,308,311,326,327 finite mathematical witnesses")

def check_sources(root):
    main=(root/"main.tex").read_text(encoding="utf8")
    families=(
        ("problems",5,r"volume1-problems-[^}]+\.tex"),
        ("hints",1,r"volume1-original-hints-[^}]+\.tex"),
        ("answers",3,r"volume1-original-answers-[^}]+\.tex"),
    )
    all_ids={}
    for kind,nfiles,pattern in families:
        names=re.findall(r"\\(?:input|TapaInput)\{chapters/("+pattern+r")\}",main)
        assert len(names)==nfiles,(kind,len(names),names)
        assert len(names)==len(set(names)),(kind,"repeated chapter")
        ids=[]
        typed=[]
        for name in names:
            content=(root/"chapters"/name).read_text(encoding="utf8")
            if kind=="hints":
                # Eight historical segments: original content is audited against Git blobs
                # at consolidation time; these markers retain their recoverable boundaries.
                assert content.count("% === MERGED SOURCE BEGIN: ") == 8
                assert content.count("% === MERGED SOURCE END: ") == 8
                assert len(re.findall(r"(?m)^\\TapaCloseBox$", content)) == 7
            if kind=="answers":
                assert content.count("% === MERGED SOURCE BEGIN: ") == 5
                assert content.count("% === MERGED SOURCE END: ") == 5
                assert len(re.findall(r"(?m)^\\TapaCloseBox$", content)) == 4
            if kind=="problems":
                expected_segments={
                    "volume1-problems-001-074.tex":3,
                    "volume1-problems-075-148.tex":4,
                    "volume1-problems-149-222.tex":4,
                    "volume1-problems-223-296.tex":4,
                    "volume1-problems-297-333.tex":2,
                }
                count=expected_segments[name]
                assert content.count("% === MERGED SOURCE BEGIN: ") == count
                assert content.count("% === MERGED SOURCE END: ") == count
                assert len(re.findall(r"(?m)^\\TapaCloseBox$", content)) == count-1
            if kind=="problems":
                rows=[("problem",int(n)) for n in
                      re.findall(r"(?m)^\\tapaproblem\{(\d+)（",content)]
            elif kind=="hints":
                rows=[("hint",int(n)) for n in
                      re.findall(r"(?m)^\\tapasoriginalhint\{(\d+)\}",content)]
            else:
                rows=[(t,int(n)) for t,n in
                      re.findall(r"(?m)^\\tapasoriginal(answer|comment)\{(\d+)\}",content)]
            m=re.search(r"-(\d{3})-(\d{3})\.tex$",name)
            assert m,name
            lo,hi=map(int,m.groups())
            assert rows and all(lo<=n<=hi for _,n in rows),(name,rows)
            assert [n for _,n in rows]==sorted(n for _,n in rows),name
            ids.extend(n for _,n in rows)
            typed.extend(rows)
        assert ids==sorted(ids),(kind,"out of order")
        if kind in ("problems","hints"):
            assert len(ids)==len(set(ids)),(kind,"repeated ID")
        else:
            # One problem may have both an answer and a comment.
            assert len(typed)==len(set(typed)),"duplicate same-kind answer"
        all_ids[kind]=ids
        print("PASS:",kind,nfiles,"files;",len(ids),"entries;",
              len(set(ids)),"unique problem IDs")
    assert all_ids["problems"]==list(range(1,334))
    assert len(all_ids["hints"])==168
    assert len(all_ids["answers"])==273
    assert len(set(all_ids["answers"]))==234  # 39 numbered problems carry both an answer and a comment
    assert all(1<=n<=333 for n in all_ids["hints"]+all_ids["answers"])

    qa=(root/"quality-check.md").read_text(encoding="utf8")
    assert "- **第一卷88**：原书整数列互异" not in qa
    assert "- 第152题印本Heron公式根式前系数疑似多余" not in qa
    assert "- **第一卷308题**：保留其迹二次型提示" not in qa
    assert "第一卷311题（旧质检误判正式撤销）" in qa
    assert "第一卷第275题（PDF物理第90页；2026-10-24撤销历史误判）" in qa
    q308=(root/"chapters/volume1-problems-297-333.tex").read_text(encoding="utf8")
    q275=(root/"chapters/volume1-problems-223-296.tex").read_text(encoding="utf8")
    a326=(root/"chapters/volume1-original-answers-258-333.tex").read_text(encoding="utf8")
    a083=(root/"chapters/volume1-original-answers-001-148.tex").read_text(encoding="utf8")
    assert "原书实印错误（原PDF物理第136页图像确认）" in a083
    assert r"\sum_{n=1}^{\infty}\frac{H_n}{n^2}" in a083
    assert "2\zeta(3)" in a083
    assert "确实印作" in a083 and r"$-139/(5140n^3)$" in a083
    assert r"$-139/(51840n^3)$" in a083
    assert "第95题原印渐近式错误" in a083
    assert r"u_n\sim\frac3{n^2}" in a083
    assert r"\sim\frac3{n^3}" in a083
    assert r"\frac{(\operatorname{tr}A)^2}{2}" in q308
    assert "正式撤销历史质检误判" in q308
    assert r"f(x)=\frac x2" in q275
    assert "本轮新确认的原印整数边界错误" in a326
    assert "原版物理第165页式(1)的确定数学错误" in a326
    print("PASS: 333 problems, 168 hints, 234 authored question IDs / 273 answer-comment blocks")
    print("PASS: original 83/95 author misprints and corrected mathematical formulas")
    print("PASS: source-original corrections and three stale-errata regressions")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--math-only",action="store_true")
    parser.add_argument("--root",type=Path,default=ROOT)
    ns=parser.parse_args()
    check_math()
    if not ns.math_only:
        check_sources(ns.root)
    print("Scope: finite math and source integrity; not PDF or full proof acceptance.")
