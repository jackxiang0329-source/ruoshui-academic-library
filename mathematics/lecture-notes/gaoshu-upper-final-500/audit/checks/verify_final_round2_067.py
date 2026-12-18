
#!/usr/bin/env python3
"""第67批专项：验证新增恒等式、极限、反例和只读凭证核验。"""
from pathlib import Path
from fractions import Fraction as F
from tempfile import TemporaryDirectory
import contextlib, hashlib, io, json, sys
import mpmath as m
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from build_book import REVIEW_EVIDENCE, verify_review_evidence
x,y,t,a,b,k,u,r=s.symbols("x y t a b k u r",positive=True)
# TK011 exact scaled identity; 24/25 are elementary expansions at zero.
X=u*t**3 # t=1/sqrt(n).
An=X/(t*t+X); Bn=X/(t**4+X)
assert s.cancel((An+Bn-1)/t-(u-1/u)/(1+(u+1/u)*t+t*t))==0
H=2*s.log(1+x)-2*x/(1+x)-x*x/(1+x)**2
assert s.simplify(s.diff(H,x)-2*x*x/(1+x)**3)==0
assert s.series(H,x,0,5).removeO()==2*x**3/3-3*x**4/2
for A in (-s.sqrt(2),s.sqrt(2)):
    z=A*x+s.Rational(2,3)*x*x
    expr=2*x*(1+z)/z
    assert s.limit((expr-A)/x,x,0)==s.Rational(4,3)
# XZ094/95/97 direct ODE checks or transformed reciprocal equations.
v=1/(1-s.log(x))
assert s.simplify(x*s.diff(v,x)-v*v)==0
w=1-(1-1/a)*s.exp(-x)
assert s.simplify(s.diff(w,x)+w)==1
assert s.simplify(s.diff(s.exp(x*x)*(1/a-s.integrate(s.exp(-t*t),(t,0,x))),x)-2*x*s.exp(x*x)*(1/a-s.integrate(s.exp(-t*t),(t,0,x))))==-1
# PD022 sign and products; JS029 reciprocal derivative via differentiation.
p,q,c=s.symbols("p q c",nonzero=True)
assert s.cancel((p*q)*(p*c)/(q*c))==p*p
u=s.sqrt(1+y*y); P=y+a*y/u
G=(u**3)/(u**3+a)
assert s.simplify(G*s.diff(P,y)-1)==0
assert s.simplify(s.diff(G,y)*G-3*a*y*u**4/(u**3+a)**3)==0
W=a*s.sqrt(1+t*t)+b*s.sqrt(1+t*t)/t
assert s.simplify(s.diff(W,t)-(a*t**3-b)/(t*t*s.sqrt(1+t*t)))==0
# PD072 exact odd integrals; PD082 the algebraic identity.
z=s.symbols('z',real=True)
odd=z*(z*z-1)*(z*z-s.Rational(3,7))
assert s.integrate(z*odd,(z,-1,1))==0
assert s.integrate(odd,(z,-1,0))/40==-s.Rational(1,1680)
assert s.simplify((p*q+c*t)**2+(p*t-c*q)**2-(p*p+c*c)*(q*q+t*t))==0
# JS088 budget and cost; JS089 slope; ZM097 barrier and limiting sup.
assert s.integrate(x*x*(5-x),(x,0,4))/4==s.Rational(32,3)
assert s.integrate(x*x*(x-3),(x,t,4))/4==t**3/4-t**4/16
J=s.exp(s.log(a)*s.exp(-x))
assert s.simplify(s.diff(J,x)+J*s.log(J))==0
L=(s.exp(k*(s.Rational(1,2)-x))-1)/k
assert s.simplify(s.diff(L,x)+k*L)==-1
assert s.simplify(s.integrate(L,(x,0,s.Rational(1,2)))-(s.exp(k/2)-1-k/2)/k**2)==0
# ZM050 sharp end comparisons and attained log coefficient.
assert s.limit(x*(s.sqrt(x*x+2*z)-x),x,s.oo)==z
m.mp.dps=45
for eps in [m.mpf('.4'),m.mpf('.01')]:
    h=lambda x:2*x-1
    ratio=3*m.quad(lambda x:h(x)**2/(1+m.sqrt(1-eps**2*h(x)**2)),[0,1])
    assert m.mpf('.5') < ratio < m.mpf('.55')
with TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
    p=Path(folder); bins={"main.pdf":b"candidate", **{n:n.encode() for n in REVIEW_EVIDENCE}}
    digest=lambda b:hashlib.sha256(b).hexdigest()
    data={"review_candidate":True,"pdf_sha256":digest(bins["main.pdf"]),
          "review_evidence_sha256":{n:digest(bins[n]) for n in REVIEW_EVIDENCE}}
    for n,v in bins.items():(p/n).write_bytes(v)
    receipt=p/"build-result.json";receipt.write_text(json.dumps(data))
    before={f.name:f.read_bytes() for f in p.iterdir()}
    assert len(verify_review_evidence(p))==4 and before=={f.name:f.read_bytes() for f in p.iterdir()}
    def reject():
        try:verify_review_evidence(p)
        except SystemExit:return
        raise AssertionError("bad evidence accepted")
    (p/"main.log").write_bytes(b"changed");reject();(p/"main.log").write_bytes(bins["main.log"])
    (p/"final-review.txt").unlink();reject();(p/"final-review.txt").write_bytes(bins["final-review.txt"])
    data["review_evidence_sha256"]["unexpected"]=digest(b"");receipt.write_text(json.dumps(data));reject()
print("第67批：尺度反演、导数峰、区间锐界、构造反例与凭证读取/损坏/缺件拒绝均通过。")

