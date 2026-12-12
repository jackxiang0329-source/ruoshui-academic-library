"""第68轮：施泰纳圆链非同心构型、帕普斯链及福特圆的精确回归。"""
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
def invcircle(a,r):
    d=norm(a)-r*r
    return a/d,abs(r/d)
# 044: unit inversion centered at (1/2,0) in concentric annulus.
K=v(R(1,2),0)
O,U=invcircle(-K,s.Integer(1)); C,V=invcircle(-K,s.Integer(3))
ck(O==v(R(2,3),0));ck(U==R(4,3));ck(C==v(R(2,35),0));ck(V==R(12,35))
d=O[0]-C[0];ck(d==R(64,105));ck(d<U-V)
ck(eq(((U-V)**2-d*d)/((U+V)**2-d*d),R(1,4)))
for phase in (0,1):
    circles=[]
    for i in range(6):
        a=(2*i+phase)*s.pi/6
        P,q=invcircle(v(2*s.cos(a),2*s.sin(a))-K,s.Integer(1))
        ck(eq(norm(P-O),(U-q)**2));ck(eq(norm(P-C),(V+q)**2));ck(U>q>0)
        circles.append((P,q))
    for i,j in combinations(range(6),2):
        P,q=circles[i];Q,w=circles[j]
        gap=s.simplify(norm(P-Q)-(q+w)**2)
        ck(gap==0 if (j-i) in (1,5) else gap>0)
# 046: exact adjacent tangency and nonadjacent separation.
for A,B in ((3,1),(5,2),(R(7,3),R(2,3))):
    circles=[]
    for i in range(8):
        D=s.Integer(A*B)+i*i*(A-B)**2 if isinstance(A,int) else A*B+i*i*(A-B)**2
        P=v(A*B*(A+B)/D,2*i*A*B*(A-B)/D)
        q=A*B*(A-B)/D
        ck(eq(P[1],2*i*q));ck(eq(norm(P-v(A,0)),(A-q)**2));ck(eq(norm(P-v(B,0)),(B+q)**2))
        circles.append((P,q))
    for i,j in combinations(range(8),2):
        P,q=circles[i];Q,w=circles[j]
        ck(eq(norm(P-Q)-(q+w)**2,4*(j-i-1)*(j-i+1)*q*w))
# 040: exact point of tangency of two Ford circles.
for p,q,r,t in ((0,1,1,1),(1,3,1,2),(-1,2,0,1),(2,5,1,2)):
    A=v(R(p,q),R(1,2*q*q));B=v(R(r,t),R(1,2*t*t))
    a,b=A[1],B[1];T=v(R(p*q+r*t,q*q+t*t),R(1,q*q+t*t))
    ck(abs(p*t-r*q)==1);ck(eq(norm(T-A),a*a));ck(eq(norm(T-B),b*b));ck(T==(b*A+a*B)/(a+b))
print(f'第68轮：{n}项精确断言通过；仅核验指定构型。')
