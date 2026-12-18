#!/usr/bin/env python3
"""第60批：最大值分支的极小点、有限三角证法、统一书目信息。"""
from pathlib import Path
from math import comb
import inspect
import sys

import mpmath as mp
import sympy as sp

lam=sp.symbols("lam", positive=True)
x=1/(lam+sp.sqrt(lam**2+lam-1))
assert sp.simplify((1-lam)*x**2-2*lam*x+1)==0
c=sp.Rational(2,3)
assert x.subs(lam,c)==1
assert sp.simplify(sp.diff(x,lam).subs(lam,c))==-sp.Rational(9,2)
assert sp.simplify(sp.diff(x,lam).subs(lam,c)**2/x.subs(lam,c))==sp.Rational(81,4)

mp.mp.dps=85
def score(z,p):
    return max(z+1/z,p*(z+2))
samples=0
for p in [mp.mpf(j)/10 for j in range(1,41)]+[mp.mpf(2)/3,mp.mpf(10),mp.mpf(100)]:
    cut=mp.mpf(2)/3
    t=mp.mpf(1) if p<=cut else 1/(p+mp.sqrt(p*p+p-1))
    v=score(t,p)
    if p>cut:
        assert abs(t+1/t-p*(t+2))<mp.mpf("1e-80")
    for factor in [".1",".4",".8",".999","1.001","1.2","2","10"]:
        assert v<score(t*mp.mpf(factor),p)
        samples+=1
for k in (5,8,14,23):
    eps=mp.mpf(10)**-k
    p=mp.mpf(2)/3+eps
    t=1/(p+mp.sqrt(p*p+p-1))
    assert abs((t-1)**2/t/eps**2-mp.mpf(81)/4)<1000*eps
    samples+=1

z=sp.symbols("z")
finite=0
for n in range(15):
    choose_cos=n%2==0
    indices=range(0,n+1,2) if choose_cos else range(1,n+1,2)
    # 独立的有限二项式展开；正文只用实三角和角公式。
    P=sp.expand(sum((-1)**(j//2)*comb(n,j)*z**j*(1-z**2)**((n-j)//2) for j in indices))
    assert sp.degree(P,z)==n
    assert sp.expand((1-z*z)*sp.diff(P,z,2)-z*sp.diff(P,z)+n*n*P)==0
    a=[P.subs(z,0),sp.diff(P,z).subs(z,0)]
    for k in range(n+1):
        a.append((k*k-n*n)*a[k])
        assert a[k]==sp.diff(P,z,k).subs(z,0)
        finite+=1
    for u in ["-.83","-.37","0",".22",".87"]:
        u=mp.mpf(u)
        value=mp.polyval([mp.mpf(int(k)) for k in sp.Poly(P,z).all_coeffs()],u)
        exact=(mp.cos if choose_cos else mp.sin)(n*mp.asin(u))
        assert abs(exact-value)<mp.mpf("1e-75")
        finite+=1

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root))
import build_book
metadata=root/"layout/book-metadata.tex"
s=metadata.read_text()
assert s.count(r"\title{\GaoshuBookTitle}")==s.count(r"\author{\GaoshuBookAuthor}")==1
for part in ["main.tex","layout/standalone.tex"]:
    head=(root/part).read_text().split(r"\begin{document}",1)[0]
    assert head.count(r"\input{layout/book-metadata.tex}")==1
    assert r"\author{" not in head and r"\title{" not in head
assert r"\GaoshuBookAuthor" in (root/"layout/cover.tex").read_text()
assert "layout/book-metadata.tex" in inspect.getsource(build_book.prepare_inputs)
print(f"第60批通过：4 项符号恒等式、{samples} 项极值与阈值对照、{finite} 项有限三角检验及共有元数据检查。")
