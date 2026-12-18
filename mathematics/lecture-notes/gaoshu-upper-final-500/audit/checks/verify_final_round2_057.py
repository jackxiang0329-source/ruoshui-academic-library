#!/usr/bin/env python3
"""第57批：边值可达性、单调阈值及归档保真核验。"""
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re

import mpmath as mp
import sympy as sp

x,b=sp.symbols("x b", real=True)
C,S=sp.cosh(1),sp.sinh(1)
d=(b-C)/S
u=sp.cosh(x)+d*sp.sinh(x)
for expr in (sp.diff(u,x,2)-u,u.subs(x,0)-1,u.subs(x,1)-b,
             sp.diff(u,x).subs(x,1)-(b*C-1)/S,
             u**2-sp.diff(u,x)**2-(2*b*C-1-b*b)/S**2):
    assert sp.simplify(sp.expand(expr))==0

mp.mp.dps=55
c,s=mp.cosh(1),mp.sinh(1)
checks=0
for B in [mp.mpf(i)/40 for i in range(1,120)]+[1/c,c]:
    D=(B-c)/s
    fun=lambda t: mp.cosh(t)+D*mp.sinh(t)
    slopes=[mp.sinh(i/8)+D*mp.cosh(i/8) for i in range(9)]
    assert all(l<r for l,r in zip(slopes,slopes[1:]))
    if B>=c:
        assert slopes[0]>=0 and slopes[1]>0
    elif B<=1/c:
        assert slopes[-1]<=mp.mpf("1e-50") and slopes[-2]<0
    else:
        t=mp.atanh(-D)
        assert 0<t<1 and mp.almosteq(fun(t),mp.sqrt(2*B*c-1-B**2)/s)
    checks+=1

def ramp(x,n):
    A=mp.mpf(1)/n
    if x<A: return n*x*x/2
    if x<1-A: return x-A/2
    return 1-A-n*(1-x)**2/2

def ratio(a,m,n,theta=1):
    grid=[mp.mpf(1)/n,1-mp.mpf(1)/n]
    f=lambda x:mp.exp(theta*m*ramp(x,n))
    integ=lambda t:mp.quad(f,[0]+sorted({j for j in grid if 0<j<t})+[t])
    return integ(a)/integ(1)

count=0
for M in map(mp.mpf,[".1","1","3","9"]):
    for a in map(mp.mpf,[".07",".35",".5",".8",".99"]):
        low=mp.expm1(M*a)/mp.expm1(M)
        for n in [2,4,16,64]:
            v=ratio(a,M,n)
            assert low < v < a
            assert abs(v-low) <= mp.expm1(M/n)
            count+=1
        target=(a+low)/2
        n=128
        assert ratio(a,M,n)<target
        lo,hi=mp.mpf(0),mp.mpf(1)
        for _ in range(22):
            theta=(lo+hi)/2
            if ratio(a,M,n,theta)>target: lo=theta
            else: hi=theta
        assert abs(ratio(a,M,n,(lo+hi)/2)-target)<mp.mpf("1e-6")
        count+=1

root=Path(__file__).resolve().parents[2]
folder=root/"audit"
archive=folder/"history/final-review-round2-41-56.md"
body=archive.read_bytes().split(b"\n## ",1)[1]
body=b"## "+body
orig=body.replace(b"](final-review-round2-21-40.md)",b"](history/final-review-round2-21-40.md)")
assert sha256(orig).hexdigest()=="7f4a8907bfe73fa49109379959bef327c720efc46c24c80e65f2c48ce1330185"
assert body.count(b"\n## ")+1==16
links=0
for file in [archive,folder/"final-review-round2.md",folder/"history/README.md",
             folder/"history/final-review-round2-21-40.md"]:
    for link in re.findall(r"\]\(([^)\s]+)\)",file.read_text()):
        url=urlsplit(link)
        if not url.scheme and url.path:
            assert (file.parent/unquote(url.path)).exists(),(file,link)
            links+=1
print(f"第57批通过：5 项符号校验、{checks} 组单调阈值、{count} 组可达区间；16 批归档及 {links} 个内部链接通过。")

