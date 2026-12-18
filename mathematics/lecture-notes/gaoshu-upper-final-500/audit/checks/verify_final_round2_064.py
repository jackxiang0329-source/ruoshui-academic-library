#!/usr/bin/env python3
"""验证 ZM076 的均值与三阶项，ZM100 的界，以及构建凭证哈希。"""
from pathlib import Path
from tempfile import TemporaryDirectory
import contextlib, hashlib, io, json, sys
import mpmath as m
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from build_book import REVIEW_EVIDENCE, write_build_result
from verify_final_review import LedgerSummary
x,z=s.symbols('x z',real=True)
f=(s.exp(2*z)-1)/(s.exp(2*z)+1)
assert s.series(f,z,0,5).removeO()==z-z**3/3
assert s.integrate((x*x-s.Rational(1,3))**3,(x,0,1))==s.Rational(16,945)
f,a=s.symbols('f a',positive=True)
assert s.cancel((1/f-1/a)/(1/f+1/a)+(f-a)/(f+a))==0
m.mp.dps=55
def eq(f):
    return m.findroot(lambda c:m.quad(lambda x:m.tanh((f(x)-c)/2),[0,1]),(f(m.mpf(0)),f(m.mpf(1))))
cases=0
for ep in [m.mpf('.8'),m.mpf('-.2'),m.mpf('.01'),m.mpf('-.001'),m.mpf('.0002')]:
    g=lambda x:ep*x*x
    c=eq(g)
    assert abs(c+eq(lambda x:-g(x)))<m.mpf('1e-48')
    A=m.quad(lambda x:m.exp(g(x)),[0,1])
    H=1/m.quad(lambda x:m.exp(-g(x)),[0,1])
    assert H<m.exp(c)<A
    assert m.sign(c-ep/3)==-m.sign(ep)
    if abs(ep)<m.mpf('.02'):
        assert abs((c-ep/3)/ep**3+m.mpf(4)/2835)<ep**2/50
    cases+=1
K,C,eta,b,z1,z2=s.symbols('K C eta b z1 z2',positive=True)
assert s.integrate(x**2/(4*a*a),(x,0,eta))==eta**3/(12*a*a)
assert s.expand((-1-x*x*z1*z1)-(-1-x*x*z2*z2)+x*x*(z1+z2)*(z1-z2))==0
for a0 in [m.mpf('.05'),m.mpf('.2'),m.mpf(1),m.mpf(5),m.mpf(20)]:
    et=min(1/(4*a0),(3*a0/4)**(m.mpf(1)/3))
    lim=1/a0-et**3/(12*a0*a0)
    assert lim>et and lim>0
    assert 1/a0-et-et**3/(3*a0*a0)>=1/(2*a0)-m.mpf('1e-49')
# High precision numerical branch, independent of the difference formula.
with m.workdps(32):
    u1=m.odefun(lambda t,z:-1-t*t*z*z,0,m.mpf('1'))
    u2=m.odefun(lambda t,z:-1-t*t*z*z,0,m.mpf('.5'))
    for t in [m.mpf('.02'),m.mpf('.1'),m.mpf('.22')]:
        d0=m.mpf('.5')
        assert u1(t)-u2(t)>d0*m.exp(-m.mpf('1.5')*t**3/3)
        got=-3*m.log((u1(t)-u2(t))/d0)/t**3
        assert m.mpf('1.5')-2*t<got<m.mpf('1.5')
with TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
    out=Path(tmp);review=LedgerSummary({},500,500)
    diagnostic={"log_check_passed":False}
    write_build_result(out,diagnostic)
    assert 'review_evidence_sha256' not in json.loads((out/"build-result.json").read_text())
    (out/"build-result.json").unlink()
    (out/"main.log").write_bytes(b"log bytes\n")
    try:
        write_build_result(out, {"review_candidate":True}, review)
    except FileNotFoundError:
        assert not (out/"build-result.json").exists()
    else:
        raise AssertionError("Incomplete evidence unexpectedly produced a candidate")
    (out/"math-regression.txt").write_bytes(b"build checks\n")
    write_build_result(out, {"review_candidate":True}, review)
    contents=json.loads((out/"build-result.json").read_text())
    assert set(contents["review_evidence_sha256"])==set(REVIEW_EVIDENCE)
    for name,digest in contents["review_evidence_sha256"].items():
        assert hashlib.sha256((out/name).read_bytes()).hexdigest()==digest
    p=out/"main.log"
    p.write_bytes(p.read_bytes()+b"!")
    assert hashlib.sha256(p.read_bytes()).hexdigest()!=contents["review_evidence_sha256"][p.name]
print(f'ZM076: {cases} independent integral balances and cubic coefficient; ZM100: 5 bounds and 3 ODE samples; review evidence hashes and failure gate checked')
