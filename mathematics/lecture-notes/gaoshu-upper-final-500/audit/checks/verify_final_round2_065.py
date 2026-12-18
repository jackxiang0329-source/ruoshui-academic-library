
#!/usr/bin/env python3
"""独立检查第65批十道题的关键式、区间或极限及批量构建门禁。"""
from pathlib import Path
import contextlib, hashlib, io, subprocess, sys, tempfile
from unittest.mock import patch
import mpmath as m
import sympy as s
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
import verify_all_math as runner
x,a,z=s.symbols("x a z",positive=True)
# JS055 primitive and folded log JS054.
w=s.sqrt(1+x*x); L=s.asinh(x)
F=(1-a)*s.atan(x)-L/w
assert s.simplify(s.diff(F,x)-(x*L/w**3-a/(1+x*x)))==0
assert s.limit(x*F.subs(a,1)+s.log(x),x,s.oo)==-s.log(2)
assert s.limit((s.cos(s.pi+x)+1)/x**2,x,0)==s.Rational(1,2)
assert s.limit(-s.sin(x)*s.log(1-s.cos(x))/x,x,0)==s.oo
# PD097 positivity and the exact curvature; PD096 Euler substitution.
Y=1+s.exp(-x)+s.exp(-x*x)/3
assert s.diff(s.log(Y),x,2).subs(x,0)==-s.Rational(2,49)
assert s.exp(s.Rational(-1,4))>s.Rational(3,4)
lam=s.symbols("lambda",positive=True)
for mode in [x**4/(4+lam),x*x*s.cos(s.sqrt(lam)*s.log(x)),x*x*s.sin(s.sqrt(lam)*s.log(x))]:
    value=s.simplify(x*x*s.diff(mode,x,2)-3*x*s.diff(mode,x)+(4+lam)*mode)
    assert value in (0,x**4)
assert s.simplify((x*x*s.diff(x*x*s.log(x),x,2)-3*x*s.diff(x*x*s.log(x),x)+4*x*x*s.log(x)))==0
# JS090 speed identity and envelope loss.
v=a*s.exp(x)/s.sqrt(1+a*a*s.exp(2*x))
assert s.simplify(s.diff(v,x)-v*(1-v*v))==0
phi=(1+s.sqrt(5))/2
assert s.simplify((phi-1/phi)/2-s.Rational(1,2))==0
# XZ088 exact washer integrals, XZ072 three global candidate values.
h=(1-z*z)/4;p=z*z/4-x*x
assert s.integrate(p,(x,-z/2,z/2))==z**3/6
assert s.expand(s.integrate(p*p+2*h*p,(x,-z/2,z/2))-z**5/30-h*z**3/3)==0
t=s.symbols("t",real=True)
G=z*z*(s.log(z)+t-s.Rational(1,2))/2
assert s.simplify(G.subs(z,1)-2*G.subs(z,s.Rational(1,2))-(t-(s.Rational(1,2)-s.log(2)))/4)==0
# JS067 exact derivative and independent moment quadrature.
r=(s.sqrt(x)-s.sqrt(1-x))/(s.sqrt(x)+s.sqrt(1-x))
U=s.sqrt(x*(1-x))
assert s.simplify(s.diff(-U+s.log(1+2*U)/2,x)-r)==0
m.mp.dps=38
r0=lambda x:(m.sqrt(x)-m.sqrt(1-x))/(m.sqrt(x)+m.sqrt(1-x))
assert abs(m.quad(lambda x:x*r0(x),[0,m.mpf('.5'),1])-(m.mpf('.5')-m.pi/8))<m.mpf('1e-34')
# TK034 direct grid comparison; TK092 verify both inverse corrections.
for p0 in [m.mpf('1.4'),m.mpf(2),m.mpf('2.5'),m.mpf(5)]:
    for x0 in [m.mpf('-3'),m.mpf('-.2'),m.mpf(0),m.mpf('.3'),m.mpf('1.5'),m.mpf(7)]:
        opt=m.sign(x0)*min(1,(abs(x0)/p0)**(1/(p0-1)))
        val=lambda t:x0*t-abs(t)**p0
        assert all(val(opt)>=val(m.mpf(j)/100)-m.mpf('1e-36') for j in range(-100,101))
b=m.exp(m.mpf(1)/4)
with m.workdps(70):
    b=m.exp(m.mpf(1)/4)
    for u in [m.mpf(20),m.mpf(80),m.mpf(300)]:
        ell=u-m.log(1+4*u)/2
        resid=u+m.mpf(1)/4-ell-m.log(ell)/2
        assert abs(resid-m.log(2)-m.mpf(1)/4)<3*m.log(u)/u
    for eps in [m.mpf('1e-4'),m.mpf('1e-7'),m.mpf('1e-10')]:
        y=b-eps
        power=y*y*(1-4*m.log(y))
        assert abs(eps/power-1/(4*b))<eps
# Archive reversible normalization and preserved anchors.
arc=ROOT/"audit/history/final-review-round2-57-64.md"
body=b"## "+arc.read_bytes().split(b"\n## ",1)[1]
orig=body.replace(b"](final-review-round2-41-56.md)",b"](history/final-review-round2-41-56.md)")
assert hashlib.sha256(orig).hexdigest()=="316da03ce241758337dce62c95bde602cf89ca518e22e1ce91d1bd9835b7c093"
headers=[l for l in body.decode().splitlines() if l.startswith("## ")]
current=(ROOT/"audit/final-review-round2.md").read_text()
assert len(headers)==8
for heading in headers:
    label,date=heading.removeprefix("## ").rstrip("）").split("（")
    anchor=label+date
    entry=f'<a id="{anchor}"></a>[{label}](history/{arc.name}#{anchor})'
    assert current.count(f'<a id="{anchor}">')==1 and current.count(entry)==1
# Exercise real concurrent children with intentionally out-of-order completion.
with tempfile.TemporaryDirectory() as folder:
    root=Path(folder)
    (root/"gate.py").write_text("print('gate')\n")
    (root/"slow.py").write_text("import time; time.sleep(0.12); print('slow-output')\n")
    (root/"fast.py").write_text("print('fast-output')\n")
    with patch.object(runner,"ROOT",root),patch.object(runner,"TOPIC_CHECK","gate.py"),patch.object(runner,"collect_scripts",return_value=["slow.py","fast.py"]):
        log=io.StringIO()
        with contextlib.redirect_stdout(log):
            runner.main(2)
        assert log.getvalue().index("slow-output")<log.getvalue().index("fast-output")
        (root/"fast.py").write_text("print('forced-failure'); raise SystemExit(6)\n")
        log=io.StringIO()
        try:
            with contextlib.redirect_stdout(log):runner.main(2)
        except subprocess.CalledProcessError as exc:
            assert exc.returncode==6
            assert "forced-failure" in log.getvalue() and "全部" not in log.getvalue()
        else:raise AssertionError("parallel failure was accepted")
print("第65批：十题专项核验、24组截断幂、归档往返和并发日志顺序及失败门禁通过。")

