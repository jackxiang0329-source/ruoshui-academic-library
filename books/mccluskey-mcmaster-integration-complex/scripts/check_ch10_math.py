#!/usr/bin/env python3
"""Independent numerical and residue regressions for §10.6 exercises.

This checker uses only Python's standard library. Passing numerical checks
does not mean a theorem proof, page-by-page text match, or visual QA.
"""
import cmath
import math

PI = math.pi


def simpson(f, a, b, n=16000):
    assert n % 2 == 0
    h = (b-a)/n
    acc = f(a)+f(b)
    for k in range(1, n):
        acc += (4 if k%2 else 2)*f(a+k*h)
    return h*acc/3


def close(name, got, target, tol=1e-7):
    if abs(got-target)>tol:
        raise AssertionError(f"{name}: {got} != {target}, tol={tol}")


def run():
    close("10.6.2",simpson(lambda t:1/(17+8*math.cos(t)),0,2*PI),2*PI/15)
    close("10.6.3",simpson(lambda t:1/(13-5*math.sin(t)),0,PI/2),math.atan(1.5)/6)
    close("10.6.4",simpson(lambda t:1/(7+3*math.cos(t)-2*math.sin(t)),0,2*PI),PI/3)
    # x=tan(pi*u/2) maps the whole real axis to u in [-1,1].
    def q5(u):
        if abs(u)==1:return PI/2
        t=PI*u/2;z=math.tan(t)
        return (z*z-z+2)/(z**4+10*z*z+9)*PI/(2*math.cos(t)**2)
    close("10.6.5",simpson(q5,-1,1),5*PI/12)
    def q6(u):
        t=PI*u/2;c=math.cos(t)
        if abs(c)<1e-13:return PI/2
        z=math.tan(t)
        return (z*z+5)/(z**4+81)*PI/(2*c*c)
    close("10.6.6",simpson(q6,0,1),7*PI/(27*math.sqrt(2)))
    close("10.6.7",simpson(lambda x:2*math.cos(x)/(x**4+4),0,45),
          PI/(4*math.e)*(math.cos(1)+math.sin(1)),tol=2e-6)
    close("10.6.8",simpson(lambda x:math.cos(x)/((x*x+1)*(x*x+2)*(x*x+3)),0,50),
          PI/4*(math.exp(-1)-math.sqrt(2)*math.exp(-math.sqrt(2))
                +math.exp(-math.sqrt(3))/math.sqrt(3)))
    close("10.6.9 (n=3,a=1)",simpson(lambda x:2*math.cos(3*x)/(x*x+1)**2,0,80),
          2*PI*math.exp(-3),tol=2e-6)
    # Direct poles, not an evaluation of the real-axis oscillatory integral.
    roots=[math.sqrt(3)+1j,2j,-math.sqrt(3)+1j]
    direct10=2j*PI*sum(cmath.exp(1j*z)/6 for z in roots)
    close("10.6.10",direct10.imag,
          PI/3*(2*math.exp(-1)*math.cos(math.sqrt(3))+math.exp(-2)),1e-12)
    z=-2+1j
    direct11=PI*z*cmath.exp(3j*z)
    close("10.6.11 cos",direct11.real,PI*math.exp(-3)*(math.sin(6)-2*math.cos(6)),1e-12)
    close("10.6.11 sin",direct11.imag,PI*math.exp(-3)*(math.cos(6)+2*math.sin(6)),1e-12)
    # Real-axis pole indentation includes i*pi times real residues.
    direct12=(2j*PI*math.exp(-1)/4
             -1j*PI*(cmath.exp(1j)+cmath.exp(-1j))/4).imag/2
    close("10.6.12",direct12,PI/4*(math.exp(-1)-math.cos(1)),1e-12)
    close("10.6.13 double pole",3/(2j)+1j-2/(4j),0j,1e-12)
    # 10.6.14 PV, after pairing (0,1) with (1,infinity) by t->1/t.
    close("10.6.14",-2/7*simpson(lambda t:1/(1+t*t),0,1),-PI/14)
    def res15(a):
        if abs(a-2)<1e-10:return a/(3*a*a*(a*a+9))
        if abs(a*a+9)<1e-9:return 1/(2*(a*a*a-8))
        return a/(3*a*a*(a*a+9))
    direct15=(2j*PI*(res15(3j)+res15(-1+1j*math.sqrt(3)))+
              1j*PI*res15(2)).real
    close("10.6.15",direct15,3*PI*(13*math.sqrt(3)-18)/1586,1e-12)
    close("10.6.16",simpson(lambda t:math.cos(t)/math.cosh(t),0,22),
          PI/(2*math.cosh(PI/2)))
    close("10.6.17",2*simpson(lambda t:t/(2*math.sinh(t)) if t else .5,0,27),
          PI**2/4)
    close("10.6.18",simpson(lambda t:math.exp(-t*t/2)
          *math.cos(math.sqrt(3)*t*t/2),0,12),math.sqrt(3*PI)/4)
    print("PASS 10.6 exercises 2-18 numerical/residue regression")
    print("NOT VERIFIED: full mathematical proof, source fidelity, figures, PDF rendering")


if __name__=="__main__":
    run()
