"""第62轮：贝文点、班科夫圆及非对称双心四边形精确构型回归。"""
import sympy as s
from itertools import combinations
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def v(x,y): return s.Matrix([x,y])
def eq(a,b): return s.simplify(a-b)==0
def ds(a,b): return s.simplify((a-b).dot(a-b))
def cross(a,b): return s.det(s.Matrix.hstack(a,b))
# 112：3-4-5三角形及旁心三角形。
A,B,C=v(0,3),v(0,0),v(4,0)
I,O,V=v(1,1),v(2,R(3,2)),v(3,2)
Ia,Ib,Ic=v(3,-3),v(6,6),v(-2,2)
ck(2*O-I==V); ck(ds(I,V)==5)
for P in (A,B,C): ck(eq(ds(P,O),R(25,4)))
for P in (Ia,Ib,Ic): ck(eq(ds(P,V),25))
for P,Q,T in ((Ia,Ib,Ic),(Ib,Ic,Ia),(Ic,Ia,Ib)):
    ck(eq((I-P).dot(Q-T),0))
for X,P,Q in ((A,Ib,Ic),(B,Ic,Ia),(C,Ia,Ib)):
    ck(eq(cross(X-P,Q-P),0)); ck(eq((I-X).dot(Q-P),0))
# 220：a=2,b=1；内切链圆、班科夫圆和孪生圆。
A,B,O,T=v(-2,0),v(1,0),v(-1,0),v(0,0)
P,U,W=v(R(2,7),R(12,7)),v(-R(2,5),R(6,5)),v(R(8,13),R(12,13))
rho,r=R(6,7),R(2,3); J=v(0,r)
ck(eq(ds(P,A),(2+rho)**2));ck(eq(ds(P,B),(1+rho)**2));ck(eq(ds(P,O),(3-rho)**2))
for X,Q,a in ((U,A,2),(W,B,1)):
    ck(eq(ds(X,Q),a*a));ck(eq(ds(X,P),rho*rho));ck(eq(cross(X-Q,P-Q),0))
for X in (T,U,W): ck(eq(ds(X,J),r*r))
for X,Q,a in ((v(-r,4*s.sqrt(3)/3),A,2),(v(r,2*s.sqrt(6)/3),B,1)):
    ck(eq(ds(X,Q),(a+r)**2));ck(eq(ds(X,O),(3-r)**2));ck(eq(abs(X[0]),r));ck(X[1]>r)
# 242：非对称双心四边形，四边切触、共圆、对角线共点。
A,B,C,D=v(1,-2),v(1,R(3,2)),v(-R(11,13),R(19,26)),v(-R(17,15),-R(2,5))
E,F,G,H=v(1,0),v(-R(5,13),R(12,13)),v(-R(63,65),R(16,65)),v(-R(3,5),-R(4,5))
K,O=v(-R(31,65),R(12,65)),v(R(31,48),-R(1,4))
for X,Y,T in ((A,B,E),(B,C,F),(C,D,G),(D,A,H)):
    ck(eq(T.dot(T),1));ck(eq(T.dot(X),1));ck(eq(T.dot(Y),1));ck((T-X).dot(T-Y)<0)
for P in (A,B,C,D): ck(eq(ds(P,O),R(7345,2304)))
for X,Y in ((A,C),(B,D),(E,G),(F,H)):
    ck(eq(cross(K-X,Y-X),0));ck((K-X).dot(K-Y)<0)
ck(eq((G-E).dot(H-F),0));ck(eq((C-A).dot(D-B),-R(5,4)))
ck(eq(ds(A,E)*ds(C,F),1));ck(eq(ds(B,E)*ds(D,G),1))
print(f'第62轮：{n}项精确断言通过；仅核验指定构型。')
