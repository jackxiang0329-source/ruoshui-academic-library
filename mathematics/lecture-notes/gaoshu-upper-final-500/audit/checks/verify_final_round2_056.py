#!/usr/bin/env python3
"""第56批：指数折线的极限、有限尺度余项、构建输入快照失效测试。"""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
import sys

import mpmath as mp
import sympy as sp

h = sp.symbols("h")
b = sp.series((sp.exp(h)-1)/h, h, 0, 5).removeO()
d = sp.series(1+b*sp.log(b)-b, h, 0, 4).removeO()
assert d == h**2/8+h**3/16
k = sp.symbols("k")
s = h/2+k*h**2
f = sp.series(d.subs(h,s)-sp.exp(s)*d.subs(h,h-s), h, 0, 4).removeO()
assert sp.solve(f.coeff(h,3),k)==[sp.Rational(1,16)]
assert sp.series(d.subs(h,s.subs(k,sp.Rational(1,16))),h,0,4).removeO()==h**2/32+h**3/64

mp.mp.dps=95
def D(h):
    if h == 0:
        return mp.mpf(0)
    b=mp.expm1(h)/h
    return b*mp.log(b)-(b-1)

def split(L):
    lo,hi=L/2,L
    for _ in range(180):
        m=(lo+hi)/2
        if D(m)<mp.exp(m)*D(L-m): lo=m
        else: hi=m
    return (lo+hi)/2

sample=0
for L in map(mp.mpf,[".001",".03",".1",".25",".5","1","2","6","12","24"]):
    s=split(L)
    assert s>L/2 and abs(D(s)-mp.exp(s)*D(L-s))<mp.exp(L)*mp.mpf("1e-50")
    for j in range(1,49):
        t=L*j/49
        assert max(D(t),mp.exp(t)*D(L-t))>D(s)
        sample+=1
    for a,h0 in [(mp.mpf(0),s),(s,L-s)]:
        b=mp.expm1(h0)/h0
        c=mp.log(b)
        assert 0<c<h0
        direct=mp.exp(a)*(1+b*c-mp.exp(c))
        assert mp.almosteq(direct,mp.exp(a)*D(h0))
        sample+=1
for j in [5,8,11,14]:
    L=mp.mpf(10)**-j
    s=split(L)
    assert abs((s-L/2)/L**2-mp.mpf(1)/16)<L
    assert abs((D(s)-L**2/32)/L**3-mp.mpf(1)/64)<L
    sample+=2

exact=0
for u in [F(1,7),F(1,2),F(1),F(2)]:
    for m in range(8):
        for n in range(m+1,m+9):
            # 上界由 G(x)=x²/12 的精确余项取得，单位 K=1。
            lhs=u*u*(F(4)**(-m)-F(4)**(-n))/12
            assert lhs==u*u/4*sum(F(4)**(-j) for j in range(m+1,n+1))
            assert lhs<u*u*F(4)**(-m)/12
            exact+=1

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import build_book as build
import verify_all_math as runner
args = SimpleNamespace(compat=False, review=False)
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    history=root/"audit/history/checks"
    checks=root/"audit/checks"
    baseline=tuple(checks / p.name for p in runner.BASELINE)
    with (patch.object(build,"ROOT",root), patch.object(runner,"ROOT",root),
          patch.object(runner,"HISTORY",history),patch.object(runner,"CHECKS",checks),
          patch.object(runner,"BASELINE",baseline)):
        required = ["main.tex","layout/cover.tex","layout/standalone.tex","layout/book-metadata.tex","assemble.py",*(s[0] for s in build.SPECS),
                    *(p.as_posix() for p in build.DERIVED_OUTPUTS),"verify_topics.py",
                    "verify_final_review.py","audit/final-review.tsv","build_book.py",
                    "verify_all_math.py",runner.TOPIC_CHECK,*(p.relative_to(root) for p in baseline)]
        extra=checks/"verify_final_round2_999.py"
        required += [extra.relative_to(root)]
        for path in required:
            p=root/path
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text("initial")
        expected=build.prepare_inputs(args,True)
        assert extra.relative_to(root).as_posix() in expected[0]
        build.require_same_inputs(args,True,expected)
        for p,mutate in [(extra,lambda p:p.unlink()),
                         (checks/"verify_final_round2_998.py",lambda p:p.write_text("new")),
                         (extra,lambda p:p.write_text("edited")),
                         (root/"05-proof.tex",lambda p:p.write_text("changed input")),
                         (root/runner.TOPIC_CHECK,lambda p:p.write_text("changed gate"))]:
            old=p.read_bytes() if p.exists() else None
            mutate(p)
            try:
                build.require_same_inputs(args,True,expected)
            except SystemExit as exc:
                assert "输入或数学脚本清单有变动" in str(exc)
            else:
                raise AssertionError(f"构建误收已变化的输入：{p.name}")
            if old is None: p.unlink()
            else: p.write_bytes(old)
            build.require_same_inputs(args,True,expected)

print(f"第56批通过：{sample} 组高精度数值检验、3 项符号核对，{exact} 组有理数余项，5 种输入变动均拒绝。")
