"""第十四批：符号恒等式和有限交叉验证，不替代一般证明。"""
from fractions import Fraction as F
from math import prod
import sympy as s

z,a=s.symbols('z a', real=True)
nchecks=0
def check(x,y):
    global nchecks
    assert s.simplify(x-y)==0,(x,y)
    nchecks+=1

poly=s.series(s.log(1+a*z)-a*s.log(1+z),z,0,4).removeO()
check(poly.coeff(z,2),(a-a*a)/2)
check(poly.coeff(z,3),(a**3-a)/3)
check(s.series(z-z/(1+z),z,0,4).removeO(),z*z-z**3)
check(s.series(z*z-(z/(1+z))**2,z,0,4).removeO(),2*z**3)
for m in range(-8,9):
    coeff=(F(0),F(0))
    for j in (range(m) if m>=0 else range(m,0)):
        sign=1 if m>=0 else -1
        coeff=(coeff[0]-sign*F(j,2),coeff[1]+sign*F(3*j*j,8))
    check(coeff[0],F(m*(1-m),4))
    check(coeff[1],F(m*(m-1)*(2*m-1),16))
    for n in (10,19,51):
        p=prod(F(j+m,j) for j in range(n,2*n))
        q=prod(F(2*n+j,n+j) for j in range(m)) if m>=0 else prod(F(n+j,2*n+j) for j in range(m,0))
        check(p,q)

x,y=s.symbols('x y', positive=True)
for alpha in (s.Rational(1,4),s.Rational(1,3),s.Rational(1,2),s.Rational(2,3),s.Rational(3,4),s.S.One):
    # R-x=4, M=3: integrate the sharp envelope and recover its peak.
    diam=s.integrate(3*x**alpha,(x,0,4))
    check(diam,3*4**(1+alpha)/(1+alpha))
    # General bound coefficient is (1+alpha)/alpha; here diam at the cone
    # with height M R^alpha equals alpha*M R^(alpha+1)/(alpha+1).
    # The cone saturates the proof only when the cone is height minus t^alpha.
    diam2=s.integrate(3*(4**alpha-x**alpha),(x,0,4))
    check(((1+alpha)/alpha)**(alpha/(1+alpha))*3**(1/(1+alpha))*diam2**(alpha/(1+alpha)),3*4**alpha)
check(s.integrate(1-x,(x,0,1))+s.integrate(-(x-1)/2,(x,1,2))+s.integrate((x-3)/2,(x,2,3)),0)
print(f'第十四批：{nchecks} 项精确符号或有理数检验通过。')

