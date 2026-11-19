#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reversible archive of Aksoy's three sixth-pass contour QA programs.

Retains exact original UTF-8 source, byte sizes, and Git blob SHA-1 records.
Executes each with isolated Python globals and original __file__ path.
The original programs require SymPy and mpmath when math tests are executed.
These are finite regressions, not a proof of every theorem or compiled PDF.

  python3 qa_sixpass_06_archive.py --verify-only
  python3 qa_sixpass_06_archive.py
  python3 qa_sixpass_06_archive.py qa_sixpass_06b.py
"""
from __future__ import annotations
import hashlib
import subprocess
import sys
from pathlib import Path

ARCHIVE = {"qa_sixpass_06a.py":{"sha":"daccbe44d07e44a9526b1ca24a461584292ac4a9","bytes":2657,"source":"#!/usr/bin/env python3\n\"\"\"第6/6轮p332--338选择性习题的可重复回归；不是全书证明或编译验收。\"\"\"\nimport mpmath as mp\nimport sympy as sp\n\nmp.mp.dps = 60\nchecks = 0\n\ndef check(cond, name):\n    global checks\n    assert bool(cond), name\n    checks += 1\n\ndef close(a, b, tol=mp.mpf('1e-45')):\n    return abs(a-b) < tol\n\nI=mp.j\n# 习题3：取 f=1、gamma(t)=it，实部不与复线积分交换。\ncheck(mp.re(I)==0, '3-left')\ncheck(I != 0, '3-right')\n# 习题4：单位圆四种复微元与弧长微元\nfor val, expected, name in [\n    (mp.quad(lambda t: I, [0,2*mp.pi]), 2*mp.pi*I, '4a'),\n    (mp.quad(lambda t: I*mp.exp(I*t), [0,2*mp.pi]), 0, '4b'),\n    (mp.quad(lambda t: mp.exp(-I*t), [0,2*mp.pi]), 0, '4c'),\n    (mp.quad(lambda t: 1, [0,2*mp.pi]), 2*mp.pi, '4d')]:\n    check(close(val,expected),name)\n# 习题5a：边长1的正方形，两种方向的线段参数积分\nvertices=[0,1,1+I,I,0]\ndef boundary_integral(v):\n    return sum((mp.re(p)+mp.re(q))/2*(q-p) for p,q in zip(v[:-1],v[1:]))\ncheck(close(boundary_integral(vertices),I),'5a-ccw')\ncheck(close(boundary_integral(vertices[::-1]),-I),'5a-cw')\n# 习题5b：复指数原函数\ncheck(close(mp.quad(lambda t: mp.exp(mp.exp(I*t))*I*mp.exp(I*t),[0,mp.pi/2]),mp.exp(I)-mp.e),'5b')\n# 习题6：符号精确式和独立数值积分\nt=sp.symbols('t',real=True)\nexpr=(4*sp.exp(2*sp.I*t)-6+2*sp.sin(t))*2*sp.I*sp.exp(sp.I*t)\nexact=sp.simplify(sp.integrate(expr,(t,0,sp.pi/2)))\nexpected=sp.Rational(28,3)-sp.pi-sp.Rational(38,3)*sp.I\ncheck(sp.simplify(exact-expected)==0,'6-symbolic')\nnumerical=mp.quad(lambda x:(4*mp.exp(2*I*x)-6+2*mp.sin(x))*2*I*mp.exp(I*x),[0,mp.pi/2])\ncheck(close(numerical,mp.mpf(28)/3-mp.pi-mp.mpf(38)/3*I),'6-numeric')\n# 习题8--10：逐点检查估计引理前提\nfor k in range(81):\n    theta=mp.pi*k/80\n    z=mp.exp(I*theta)\n    check(abs(mp.exp(z)/z)<=mp.e+mp.mpf('1e-48'),f'8-{k}')\n    check(abs(2+z*z)>=1-mp.mpf('1e-48'),f'9-{k}')\nfor k in range(81):\n    z=mp.exp(2*mp.pi*I*k/80)\n    check(abs(mp.sin(z)/(z*z))<=mp.e+mp.mpf('1e-48'),f'10-{k}')\n# 数值积分仅辅助核验，不替代证明\nq8=mp.quad(lambda x:mp.exp(mp.exp(I*x))*I,[0,mp.pi])\nq9=mp.quad(lambda x:I*mp.exp(I*x)/(2+mp.exp(2*I*x)),[0,mp.pi])\nq10=mp.quad(lambda x:mp.sin(mp.exp(I*x))*I/mp.exp(I*x),[0,2*mp.pi])\ncheck(abs(q8)<=mp.pi*mp.e,'8-integral')\ncheck(abs(q9)<=mp.pi,'9-integral')\ncheck(abs(q10)<=2*mp.pi*mp.e,'10-integral')\nprint(f'PASS {checks} assertions; p332--338 selected exercises 3--6, 8--10')\nprint('exercise6 symbolic:',exact)\nprint('exercise8 |integral|:',mp.nstr(abs(q8),20))\nprint('exercise9 |integral|:',mp.nstr(abs(q9),20))\nprint('exercise10 integral:',mp.nstr(q10,20))\n"},"qa_sixpass_06b.py":{"sha":"a9b64d43daecd41b56c5304408b905c778c8123d","bytes":2493,"source":"\"\"\"第6/6轮p335--336习题1、2、7定点数学核验；非普遍证明或整书验收。\"\"\"\nimport cmath\nimport math\nimport mpmath as mp\nimport sympy as sp\n\nchecks = 0\n\ndef verify(flag, description):\n    global checks\n    assert flag, description\n    checks += 1\n\nv=[1+1j,-1+1j,-1-1j,1-1j,1+1j]\nfor k in range(4):\n    verify(abs(v[k]-v[(k+1)])-2<1e-12,f'square side {k}')\n    verify(abs((v[k+1]-v[k])/(v[(k+2)%4]-v[k+1])+1j)<1e-12,f'square turn {k}')\n# Exercise 1(b): continuity, orientation and circle equations.\ndef b1(t):return 1-cmath.exp(-1j*t)\ndef b2(t):return -1+cmath.exp(1j*(t-2*math.pi))\nverify(abs(b1(2*math.pi)-b2(2*math.pi))<1e-12,'tangency continuity')\nfor j in range(121):\n    t=2*math.pi*j/120\n    verify(abs(abs(b1(t)-1)-1)<1e-12,'first circle')\n    verify(abs(abs(b2(t)+1)-1)<1e-12,'second circle')\n# Exercise 1(c): semicircle and diameter, including continuity.\ndef c1(t):return 3*cmath.exp(1j*math.pi*(t-0.5))\ndef c2(t):return 3j*(3-2*t)\nverify(abs(c1(1)-c2(1))<1e-12,'semicircle-diameter join')\nverify(abs(c1(0)-c2(2))<1e-12,'semicircle closed')\nfor j in range(101):\n    t=j/100\n    z=c1(t)\n    verify(abs(abs(z)-3)<1e-12 and z.real>=-1e-12,'semicircle right')\n    z=c2(1+t)\n    verify(abs(z.real)<1e-12 and abs(z.imag)<=3+1e-12,'diameter')\n# Exercise 2(a),(b),(c).\nfor j in range(101):\n    t=math.pi*j/100\n    z=1+1j*cmath.exp(1j*t)\n    verify(abs(abs(z-1)-1)<1e-12 and z.real<=1+1e-12,'left semicircle')\nfor j in range(101):\n    t=-math.pi+3*math.pi*j/100\n    verify(abs(abs(cmath.exp(1j*t))-1)<1e-12,'full circle')\nfor z0 in [0,1,2-3j,-0.2+0.7j]:\n    verts=[z0,1j*z0,-z0,-1j*z0,z0]\n    for k in range(4):\n        verify(abs(abs(verts[k+1]-verts[k])-math.sqrt(2)*abs(z0))<1e-12,'square side general')\n# Exercise 7: exact symbolic endpoints and derivative, independent high precision quadrature.\nz=sp.symbols('z'); I=sp.I; a=1+I\nw=(z-a)/(z+a)\nverify(sp.simplify(w.subs(z,6*I)-(17+6*I)/25)==0,'upper endpoint')\nverify(sp.simplify(w.subs(z,-6*I)-(17-6*I)/13)==0,'lower endpoint')\nverify(sp.simplify(sp.diff(sp.log(w)/(2*a),z)-1/(z*z-2*I))==0,'antiderivative')\nmp.mp.dps=70\nang=mp.atan(mp.mpf(6)/17)\nclosed=(1-1j)/4*(mp.log(mp.mpf(13)/25)+2j*ang)\narc=mp.quad(lambda t: 6j*mp.exp(1j*t)/(36*mp.exp(2j*t)-2j),[-mp.pi/2,0,mp.pi/2])\nverify(abs(arc-closed)<mp.mpf('1e-65'),'independent numerical integral')\nverify(abs(arc.conjugate()+arc) > mp.mpf('1e-4'),'nontrivial complex value')\nprint(f'PASS: {checks} independent deterministic assertions; exercise 7 = {mp.nstr(arc,30)}')\n"},"qa_sixpass_06c.py":{"sha":"8345d3c1877afeae9c3ffc63e06bc0f0c5a06875","bytes":1169,"source":"\"\"\"Aksoy pass 06c: deterministic contour-invariance checks for printed pp.339-343.\nFinite quadrature is supplementary evidence, not a proof of homotopy invariance.\n\"\"\"\nimport mpmath as mp\nmp.mp.dps=55\nTAU=2*mp.pi\n\ndef contour(f,center,radius,orientation=1):\n    def integrand(t):\n        z=center+radius*mp.exp(1j*orientation*t)\n        return f(z)*1j*orientation*radius*mp.exp(1j*orientation*t)\n    return mp.quad(integrand,[0,mp.pi/2,mp.pi,3*mp.pi/2,TAU])\n\ndef close(actual,expected):\n    assert abs(actual-expected)<mp.mpf('1e-45'),(actual,expected)\n\nchecks=0\nfor rad in (mp.mpf('.60'),mp.mpf('1'),mp.mpf('1.50')):\n    close(contour(lambda z:1/z,0,rad),2*mp.pi*1j);checks+=1\n    close(contour(lambda z:1/z,0,rad,-1),-2*mp.pi*1j);checks+=1\nf=lambda z:1/(2*z-1)-1/(2*z+1)\nfor rad in (mp.mpf('.90'),mp.mpf('1.00')):\n    close(contour(f,0,rad),0);checks+=1\nclose(contour(f,mp.mpf('.5'),mp.mpf('.25')),mp.pi*1j);checks+=1\nclose(contour(f,mp.mpf('-.5'),mp.mpf('.25')),-mp.pi*1j);checks+=1\nclose(contour(f,mp.mpf('.5'),mp.mpf('.25'))+contour(f,mp.mpf('-.5'),mp.mpf('.25')),0);checks+=1\nprint(f'PASS: {checks} independent contour numerical assertions (55-digit precision)')\n"}}
RUNNER = (
    "import sys; from pathlib import Path; p=Path(sys.argv[1]);"
    "sys.path.insert(0,str(p.parent));sys.argv=[str(p)];"
    "src=sys.stdin.read();ns={'__file__':str(p),"
    "'__name__':'__main__','__package__':None};"
    "exec(compile(src,str(p),'exec'),ns)"
)

def verify():
    for name,item in ARCHIVE.items():
        data=item["source"].encode("utf-8")
        git_blob=b"blob "+str(len(data)).encode("ascii")+b"\0"+data
        assert len(data)==item["bytes"],(name,"UTF-8 byte size")
        assert hashlib.sha1(git_blob).hexdigest()==item["sha"],(name,"Git Blob SHA")
    print("ARCHIVE PASS: Aksoy 06a/06b/06c 3/3 originals",flush=True)

def main():
    argv=sys.argv[1:]
    if argv==["--verify-only"]:
        verify()
        return
    if any(n not in ARCHIVE for n in argv):
        sys.exit("unknown original Aksoy sixth-pass QA file")
    verify()
    for name in argv or list(ARCHIVE):
        historical=Path(__file__).resolve().parents[2]/name
        print("===== Aksoy math QA: "+name+" =====",flush=True)
        subprocess.run([sys.executable,"-c",RUNNER,str(historical)],
                       input=ARCHIVE[name]["source"],text=True,check=True,
                       cwd=Path(__file__).resolve().parents[2])

if __name__=="__main__":
    main()
