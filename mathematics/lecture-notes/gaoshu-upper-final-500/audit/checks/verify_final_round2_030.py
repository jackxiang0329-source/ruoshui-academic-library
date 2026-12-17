#!/usr/bin/env python3
"""ZM095：用圆弓精确面积和水平截面积分复核两个临界尺度。"""
import itertools
import sympy as S
import mpmath as mp
z,s,t,r,C=S.symbols("z s t r C", positive=True)
checks=0
def eq(a,b):
    global checks
    assert S.simplify(a-b)==0,(a,b)
    checks+=1
u=S.symbols("u")
area=r*r*S.acos((r-u)/r)-(r-u)*S.sqrt(2*r*u-u*u)
eq(S.diff(area,u),2*S.sqrt(u*(2*r-u)))
eq(2*S.pi*S.integrate(r*(C-r*r),(r,0,S.sqrt(C))),S.pi*C*C/2)
eq(S.integrate(S.cos(t)**4,(t,0,S.pi/2)),3*S.pi/16)
eq(S.integrate(t*(1-t*t)**S.Rational(3,2),(t,0,1)),S.Rational(1,5))
eq((1+z)**2-1-2*z,z*z)
eq(S.integrate((1-t)**S.Rational(3,2),(t,0,1)),S.Rational(2,5))

mp.mp.dps=68
def removed(s,d):
    # Exact terminal height via horizontal intersection disk radius R:
    # R²-sR=1-s+d. Integrate circle segment area in z=1+w.
    q=1-s/2
    R=1+d/(mp.sqrt(q*q+d)+q)
    W=(R-1)*(R+1)
    def seg(v):
        w=W*v
        r=mp.sqrt(1+w)
        h=max(mp.mpf(0),r-((w+s-d)/s))
        Q=r-h
        return W*(r*r*mp.acos(Q/r)-Q*mp.sqrt(max(mp.mpf(0),r*r-Q*Q)))
    return mp.quad(seg,[0,mp.mpf("0.5"),1])
for a,b in itertools.product(("0.15","0.5","0.9","1.3","1.7","1.95"),("1e-8","1e-10","1e-12")):
    s,d=mp.mpf(a),mp.mpf(b)
    val=removed(s,d)/d**(mp.mpf(5)/2)
    main=8*mp.sqrt(2)/(15*s**(mp.mpf(3)/2)*(1-s/2))
    assert abs(val/main-1)<mp.mpf("0.00002"),(a,b,val,main)
    checks+=1
for b in ("1e-6","1e-8","1e-10","1e-12","1e-16"):
    d=mp.mpf(b)
    rem=removed(mp.mpf(2),d)
    assert abs((rem-mp.pi*d*d/4)/d**(mp.mpf(5)/2)-mp.mpf("0.4"))<mp.sqrt(d),(b,rem)
    checks+=1
print(f"ZM095：{checks} 项符号及高精度有限检查通过")
