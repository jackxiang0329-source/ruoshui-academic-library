"""第59轮：等宽曲线、曲率中心、直径与周长的精确回归。"""
import sympy as s
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def eq(a,b): return s.trigsimp(s.simplify(a-b))==0
def v(x,y): return s.Matrix([x,y])
def same(a,b): return all(eq(x,y) for x,y in zip(a,b))
t=s.symbols('t', real=True)
d=s.symbols('d', positive=True)
e=s.symbols('e', real=True)
h=d/2+e*s.cos(3*t)
rho=h+s.diff(h,t,2)
u=v(s.cos(t),s.sin(t)); w=u.diff(t)
X=h*u+s.diff(h,t)*w
C=X-rho*u
ck(eq(rho,d/2-8*e*s.cos(3*t)))
ck(eq(h+h.subs(t,t+s.pi),d))
ck(eq(rho+rho.subs(t,t+s.pi),d))
ck(same(X.diff(t),rho*w))
ck(same(X-X.subs(t,t+s.pi),d*u))
ck(same(C,C.subs(t,t+s.pi)))
ck(eq(s.integrate(rho,(t,0,2*s.pi)),s.pi*d))
ck(eq(s.integrate(h*rho/2,(t,0,2*s.pi)),s.pi*(d*d/4-4*e*e)))
for k in range(12):
    a=k*s.pi/6
    sub={d:2,e:R(7,100),t:a}
    Y=X.subs(sub); U=u.subs(t,a); V=w.subs(t,a); rr=rho.subs(sub)
    ck(rr>0); ck(eq(Y.dot(U),h.subs(sub)))
    ck(eq(X.diff(t).subs(sub).dot(U),0))
    ck(eq(X.diff(t).subs(sub).dot(V),rr))
    Z=X.subs({**sub,t:a+s.pi})
    ck(same(Y-Z,2*U))
    ck(same(C.subs(sub),C.subs({**sub,t:a+s.pi})))
ck(same(X.subs({d:2,e:R(7,100),t:0}),v(R(107,100),0)))
ck(same(X.subs({d:2,e:R(7,100),t:s.pi}),v(-R(93,100),0)))
ck(same(C.subs({d:2,e:R(7,100),t:0}),v(R(63,100),0)))
ck(eq(rho.subs({d:2,e:R(7,100),t:0}),R(44,100)))
ck(eq(rho.subs({d:2,e:R(7,100),t:s.pi}),R(156,100)))
ck(eq((s.pi*(d*d/4-4*e*e)).subs({d:2,e:R(7,100)}),R(2451,2500)*s.pi))
# 080: same width, exact arc lengths.
ck(eq(2*s.pi,3*2*s.pi/3))
ck(2*(s.pi-s.sqrt(3))<s.pi)
# 172: kite of diameter 4, perpendicular width 3/2.
P=[v(-2,0),v(0,-R(1,2)),v(2,0),v(0,1)]
for i,A in enumerate(P):
    for B in P[i+1:]: ck((A-B).dot(A-B)<=16)
ck(eq((P[0]-P[2]).dot(P[0]-P[2]),16))
L=sum(s.sqrt((a-b).dot(a-b)) for a,b in zip(P,P[1:]+P[:1]))
ck(eq(L,2*s.sqrt(5)+s.sqrt(17)))
ck(L>s.sqrt(73)); ck(L<4*s.pi)
# Triangle bound, with signed perpendicular heights nonnegative.
h1,h2,D=s.symbols('h1 h2 D', nonnegative=True)
ck(eq((D*D+4*h1*h1)*(D*D+4*h2*h2)-(D*D+4*h1*h2)**2,4*D*D*(h1-h2)**2))
print(f'第59轮：{n}项精确断言通过；仅核验指定构型及符号恒等式。')
