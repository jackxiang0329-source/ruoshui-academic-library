"""第67轮：反演距离、直线圆互换、共轴圆系及有向反演距离的精确回归。"""
import sympy as s
from itertools import combinations
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def eq(a,b): return s.simplify(a-b)==0
def v(x,y): return s.Matrix([x,y])
def norm(a): return s.expand(a.dot(a))
def inv(a,k=1): return k*k*a/norm(a)
def circle_inv(a,r,k=1):
    d=norm(a)-r*r
    return k*k*a/d,k*k*r/d
def I(a,b,r,q): return s.cancel((norm(a-b)-r*r-q*q)/(2*r*q))
# 039: noncollinear, same ray, opposite ray, coincident points.
P,Q=v(3,0),v(R(3,5),R(4,5))
for a,b in ((P,Q),(P,v(1,0)),(P,v(-1,0)),(P,P)):
    A,B=inv(a,2),inv(b,2)
    ck(inv(A,2)==a);ck(inv(B,2)==b)
    ck(eq(a.dot(A),4));ck(eq(b.dot(B),4))
    ck(eq(norm(A-B)*norm(a)*norm(b),16*norm(a-b)))
ck(inv(P,2)==v(R(4,3),0));ck(inv(Q,2)==v(R(12,5),R(16,5)))
# 041: offset line, line through origin, image circle with center on normal.
for q in (v(2,0),v(2,1),v(2,-3),v(2,R(1,2))):
    X=inv(q,2);ck(eq(norm(X-v(1,0)),1));ck(inv(X,2)==q)
for q in (v(1,2),v(-2,-4),v(R(1,2),1)):
    X=inv(q,2);ck(eq(X[1],2*X[0]))
# 108: invariant circle, its fixed points, distinct swapped points.
A,r=v(R(5,4),0),R(3,4)
ck(circle_inv(A,r)==(A,r))
for X in (v(R(4,5),R(3,5)),v(R(4,5),-R(3,5))):
    ck(eq(norm(X-A),r*r));ck(inv(X)==X);ck(eq(X.dot(X-A),0))
ck(inv(v(2,0))==v(R(1,2),0));ck(eq(norm(v(2,0)-A),r*r));ck(eq(norm(v(R(1,2),0)-A),r*r))
# 109: three types, common orthogonal circles and limit-point inversion.
for c,ts,w,rho in ((-1,[-1,1],R(5,4),R(3,4)),(0,[-1,1],1,1),(1,[-R(5,4),R(5,4)],0,1)):
    ck(eq(rho*rho,w*w+c))
    for t in ts:
        U=v(t,0);r2=t*t-c
        ck(r2>0);ck(eq(norm(U-v(0,w)),r2+rho*rho))
        if c<=0:
            for y in (s.sqrt(-c),-s.sqrt(-c)): ck(eq(norm(v(0,y)-U),r2))
        else:
            for p in (v(-1,0),v(1,0)): ck(eq(norm(p-v(0,w)),rho*rho))
for t in (-3,-2,-R(5,4),R(5,4),2,3):
    U=v(t+1,0); r=s.sqrt(t*t-1); A,q=circle_inv(U,r)
    ck(A==v(R(1,2),0));ck(eq(q*q,(t-1)/(4*(t+1))))
    ck(inv(v(2,0))==A)
# 295, 102: orientation changes and unsigned external tangency failure.
A,B,r,q=v(2,0),v(0,0),s.Integer(1),R(1,2)
U,p=circle_inv(A,r); V,w=circle_inv(B,q)
ck(U==v(R(2,3),0));ck(p==R(1,3));ck(V==v(0,0));ck(w==-2)
ck(I(A,B,r,q)==R(11,4));ck(I(U,V,p,w)==R(11,4));ck(I(U,V,p,abs(w))==-R(11,4))
ck(norm(A-B)>(r+q)**2);ck(norm(U-V)<(abs(w)-p)**2)
# Exact identity for several exterior/exterior pairs.
for A,B,r,q in ((v(2,0),v(4,0),R(3,5),s.Integer(1)),(v(2,0),v(0,3),R(1,2),R(2,3))):
    U,p=circle_inv(A,r);V,w=circle_inv(B,q)
    ck(I(A,B,r,q)==I(U,V,p,w))
    ck(eq((norm(A-B)-(r-q)**2)/(r*q),(norm(U-V)-(p-w)**2)/(p*w)))
print(f'第67轮：{n}项精确断言通过；仅核验指定构型。')
