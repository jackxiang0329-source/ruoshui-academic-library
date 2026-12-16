import sympy as s
import mpmath as m
from fractions import Fraction as Q
t,a,u,h,w,z=s.symbols('t a u h w z', real=True)
F=(1-a)*s.atan(t)/2-(1+a)*t/(2*(1+t*t))
checks=[s.diff(F,t)-(t*t-a)/(1+t*t)**2, s.series((1-a)*s.atan(u)/2+(1+a)*u/(2*(1+u*u)),u,0,5).removeO()-u+(a+2)*u**3/3,s.integrate((t-h/2)*(w+z*t),(t,0,h))-z*h**3/12,s.integrate(w+z*t,(t,0,h))-w*h-z*h*h/2]
assert all(s.simplify(c)==0 for c in checks)
count=len(checks)
m.mp.dps=70
for e in map(m.mpf,['0.5','0.1','0.01','0.001','0.0001']):
    A=1-e; L=m.pi*e/4
    fun=lambda r:e*m.atan(r)/2-(1+A)*r/(2*(1+r*r))
    root=m.findroot(fun,(1/L-L,1/L))
    assert root>m.sqrt(A); count+=1
    assert abs(fun(root))<m.mpf('1e-60'); count+=1
    assert abs(e*root-4/m.pi)<2*e*e; count+=1
    assert abs((root-1/L)/e+m.pi/4)<2*e; count+=1
for j in range(1,7):
    for k in range(1,5):
        H=Q(1,k); W=j*H+Q(k,2)*H*H
        C=(Q(j,2)*H*H+Q(k,3)*H**3)/W
        assert 0<C<H; count+=1
        assert C>H/2; count+=1
        assert C-H/2==Q(k,12)*H**3/W; count+=1
print(f'{count} assertions passed (symbolic, finite numerical, exact rational); general proof is separate.')
