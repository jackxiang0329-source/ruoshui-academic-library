#!/usr/bin/env python3
"""JS026：二次下界、全局切换、Taylor 反演的独立有限校验。"""
import itertools
import sympy as S
import mpmath as mp

x,a,h,t,z=S.symbols("x a h t z", real=True)
m=S.symbols("m", integer=True, positive=True)
k=(2*m-2)*a**(2*m-2)
ell=(2*m-1)*(2*m-2)*a**(2*m-3)
checks=0
def eq(u,v):
    global checks
    assert S.simplify(u-v) == 0, (u,v)
    checks += 1

# Independent factor certificate in z=x²/a².
for n in range(2,19):
    eq(z**n-1-n*(z-1),(z-1)**2*sum((n-1-j)*z**j for j in range(n-1)))
    q=x**(2*n)/S.Integer(2*n)-a**(2*n)/S.Integer(2*n)-a**(2*n-1)*(x-a)-a**(2*n-2)*(x-a)**2/2
    eq(q-q.subs(x,-x),0)
    for side in (-1,1):
        eq(q.subs(x,side*a),0)
        eq(S.diff(q,x).subs(x,side*a),0)
    eq(S.diff(q,x,2).subs(x,a),k.subs(m,n))
    eq(S.diff(q,x,3).subs(x,a),ell.subs(m,n))
# Check series independently by solving coefficient conditions.
K,L,A,B=S.symbols("K L A B", nonzero=True)
series=K*(A*t+B*t**2)+L*(A*t+B*t**2)**2/2-t
sol=S.solve([series.expand().coeff(t,i) for i in (1,2)],(A,B))[0]
eq(sol[0],1/K)
eq(sol[1],-L/(2*K**3))
eng=K*h**2/2+L*h**3/6-t*h
coeff=eng.subs(h,A*t+B*t**2).subs(dict(zip((A,B),sol))).expand()
eq(coeff.coeff(t,2),-1/(2*K))
eq(coeff.coeff(t,3),L/(6*K**3))
# Locate the optimal root with polynomial root bracketing (not Taylor initial guesses).
mp.mp.dps=75
for n,R,sgn in itertools.product((2,3,5,8,12),("0.6","1","1.7"),(-1,1)):
    r=mp.mpf(R); s=mp.mpf("1e-12")
    K0=(2*n-2)*r**(2*n-2); L0=(2*n-1)*(2*n-2)*r**(2*n-3)
    low,high=r,2*r
    for _ in range(220):
        mid=(low+high)/2
        if mid**(2*n-1)-r**(2*n-2)*mid>s: high=mid
        else: low=mid
    opt=sgn*(low+high)/2
    val=(opt**(2*n)-r**(2*n))/(2*n)-r**(2*n-2)*(opt**2-r**2)/2-sgn*s*opt
    c2=(abs(opt)-r-s/K0)/s**2
    c3=(val+r*s+s**2/(2*K0))/s**3
    for obs,expect in ((c2,-L0/(2*K0**3)),(c3,L0/(6*K0**3))):
        assert abs(obs/expect-1)<mp.mpf("0.000001"), (n,R,sgn,obs,expect)
        checks+=1
print(f"JS026：{checks} 项符号恒等式及高精度有限检查通过")
