"""第十六批：斜率分类、非三次样本及无积分余项的精确回归。"""
import sympy as S
from fractions import Fraction as Q

x=S.symbols("x", real=True)
n=0
def equal(a,b):
    global n
    assert S.simplify(a-b)==0,(a,b)
    n+=1

# f is a cubic or quartic above a nonhorizontal secant.
for i in range(-10,21):
    b=Q(i,10)
    for d in (Q(0),Q(1,20),Q(1,10)):
        g=x*(x-1)*(x-b)*(1+d*x)
        f=3-2*x+g
        k=f.subs(x,1)-f.subs(x,0)
        equal(k,-2)
        equal(S.diff(f,x).subs(x,0)-k,b)
        equal(S.diff(f,x).subs(x,1)-k,(1-b)*(1+d))
        # Strict positivity of the affine third derivative on the full interval.
        gp=S.diff(f,x,3)
        assert gp.subs(x,0)>0 and gp.subs(x,1)>0
        roots={z for z in S.solve(g,x) if 0<z<1}
        assert roots==({S.Rational(b)} if 0<b<1 else set())
        for q in (Q(1,6),Q(1,2),Q(5,6)):
            assert S.sign(g.subs(x,q))==S.sign(b-q)
            n+=1
        n+=3

H=x*x-2*(1-S.cos(x))
J=x**4/12-H
equal(H.subs(x,0),0)
equal(S.diff(H,x).subs(x,0),0)
equal(J.subs(x,0),0)
equal(S.diff(J,x).subs(x,0),0)
equal(S.diff(H,x,2),2*(1-S.cos(x)))
equal(S.diff(J,x,2),H)
equal(S.limit(H/x**4,x,0),S.Rational(1,12))
print(f"第十六批：{n} 项精确符号及有理断言通过。")

