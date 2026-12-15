import sympy as s
x,c,t,d,h=s.symbols('x c t d h', real=True)
p=s.symbols('p', positive=True)
F=s.log(1+x)-x/(1+x)
V=c-s.Rational(3,2)+2*s.exp(-c)-s.exp(-2*c)/2+(c+s.Rational(3,2))*s.exp(-4*c/3)
W=s.integrate(s.exp(-t)*(c*t-3*t*t/4),(t,0,c))+s.integrate(s.exp(-t)*(c-t/2)**2,(t,c,4*c/3))+s.integrate(s.exp(-t)*(t-c)**2,(t,4*c/3,2*c))+s.integrate(s.exp(-t)*(3*t*t/4-c*t),(t,2*c,s.oo))
v=s.sqrt(1+4*t*t)
A=s.integrate(x*(1-x)*(c-x),(x,0,c))+s.integrate(x*(1-x)*(x-c),(x,c,1))
checks=[s.diff(F,x)-x/(1+x)**2,s.integrate(1/(1+x)**2,(x,0,s.oo))-1,s.diff((x-x*x)**2,x)-2*(x-x*x)*(1-2*x),A.subs(c,d+s.Rational(1,2))-(s.Rational(1,32)+d*d/4-d**4/6),W-V,s.diff(V,c,2)-(16*c*s.exp(-4*c/3)/9+2*s.exp(-c)-2*s.exp(-2*c)),(s.diff(v,t).subs(t,1)-s.diff(v,t).subs(t,0))/24-1/(6*s.sqrt(5)),-s.Rational(7,5760)*(s.diff(v,t,3).subs(t,1)-s.diff(v,t,3).subs(t,0))-7/(3000*s.sqrt(5)),((4*c**3+(1-c)**3)/3).subs(c,d+s.Rational(1,3))-(s.Rational(4,27)+2*d*d+d**3)]
for i,z in enumerate(checks,1):
    assert s.simplify(z)==0,(i,z)
    print('PASS',i)
