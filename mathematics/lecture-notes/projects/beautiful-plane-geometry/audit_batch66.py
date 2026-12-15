"""第66轮：射影对合、投影交比、无穷远极点及笛沙格构型回归。"""
import sympy as s
from itertools import combinations
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def h(x,y): return s.Matrix([x,y,1])
def eq(a,b): return s.simplify(a-b)==0
def meet(a,b,c,d):
    p=a.cross(b).cross(c.cross(d))
    return p/p[2]
def cr(a,b,c,d): return s.cancel((c-a)*(d-b)/((c-b)*(d-a)))
# 128：同一四基点束的两种实对合。
x,y,z,t,u=s.symbols('x y z t u',real=True)
F=x*x-z*z; G=y*y-z*z
for a,b in ((-1,-1),(-1,1),(1,-1),(1,1)):
    ck(F.subs({x:a,y:b,z:1})==0); ck(G.subs({x:a,y:b,z:1})==0)
for g,J,delta in ((R(1,2),s.diag(-1,1),1),(t+1,s.Matrix([[-1,-2],[2,1]]),-3)):
    f=F.subs({x:t,z:1}); q=G.subs({y:g,z:1})
    a,b,c=s.Poly(f,t).all_coeffs(); d=s.Poly(q,t)
    A=a*d.nth(1)-b*d.nth(2); B=a*d.nth(0)-c*d.nth(2); C=b*d.nth(0)-c*d.nth(1)
    H=s.Matrix([[-B,-C],[A,B]])
    ck(eq(s.det(H),A*C-B*B)); ck(H*H==(B*B-A*C)*s.eye(2))
    ck(eq(H[0,0]*J[1,1]-H[1,1]*J[0,0],0)); ck(eq(H[0,1]*J[1,1]-H[1,1]*J[0,1],0)); ck(eq(H[1,0]*J[1,1]-H[1,1]*J[1,0],0))
    ck(s.sign(B*B-A*C)==s.sign(delta))
    ck(s.gcd(f,q)==1)
    ck(eq(f*q.subs(t,u)-f.subs(t,u)*q,(t-u)*(A*t*u+B*(t+u)+C)))
for a,b in ((1,-1),(0,-2),(2,-R(4,5))):
    ck(eq((2*a+1)*b+a+2,0)); ck(eq((2*b+1)*a+b+2,0))
for a in (s.sqrt(R(5,2)),s.sqrt(R(11,8))):
    ck(eq(a*a, R(5,2) if a==s.sqrt(R(5,2)) else R(11,8)))
ck(eq(2*t*t+2*t+2,2*(t+R(1,2))**2+R(3,2)))
# 129：两个投影中心以及切线延拓。
ts=[-2,-R(1,2),R(1,2),2]
ck(cr(*ts)==R(25,16))
for p in (-1,1,ts[0],ts[3]):
    slopes=[(s.sympify(p)+q)/2 for q in ts]
    ck(cr(*slopes)==R(25,16))
    P=h(p,R(1,2)*p*p)
    for q,m in zip(ts,slopes):
        Q=h(q,R(1,2)*q*q); l=s.Matrix([m,-1,P[1]-m*P[0]])
        ck(eq(l.dot(P),0)); ck(eq(l.dot(Q),0))
        if p==q: ck(m==p)
# 133：平移椭圆、无穷远点的极线和抛物线的无穷远极点。
M=s.Matrix([[R(1,4),0,-R(1,4)],[0,1,-R(1,2)],[-R(1,4),-R(1,2),-R(1,2)]])
O=h(1,R(1,2)); L=s.Matrix([0,0,1]); ck(M*O==-L); ck(M.det()!=0)
for inf,pol in ((s.Matrix([1,0,0]),s.Matrix([1,0,-1])/4),(s.Matrix([0,1,0]),s.Matrix([0,1,-R(1,2)]))):
    ck(M*inf==pol); ck(eq(pol.dot(O),0)); ck(eq(inf.dot(M*O),0))
for a,b in ((h(-R(3,5),-R(1,10)),h(R(13,5),-R(1,10))),(h(-R(3,5),R(11,10)),h(R(13,5),R(11,10))),(h(-R(1,5),-R(3,10)),h(-R(1,5),R(13,10))),(h(R(11,5),-R(3,10)),h(R(11,5),R(13,10)))):
    ck(eq(a.dot(M*a),0)); ck(eq(b.dot(M*b),0)); mid=(a+b)/2; ck(mid[0]==1 or mid[1]==R(1,2))
N=s.Matrix([[1,0,0],[0,0,-R(1,2)],[0,-R(1,2),0]]); I=s.Matrix([0,1,0]); ck(N*I==-L/2); ck(eq(I.dot(N*I),0)); ck(N.det()!=0)
# 134：两组三角形、有限透视轴与透视中心。
A,B,C=h(-2,1),h(2,1),h(0,-2); U,V,W=h(-R(3,2),R(3,4)),h(3,R(3,2)),h(0,-R(2,3)); P=h(0,0)
for a,b in ((A,U),(B,V),(C,W)): ck(eq(a.cross(b).dot(P),0)); ck(a!=b)
for tri in ((A,B,C),(U,V,W)): ck(s.det(s.Matrix.hstack(*tri))!=0)
X,Y,Z=meet(A,B,U,V),meet(B,C,V,W),meet(C,A,W,U)
ck(X==h(0,1)); ck(Y==h(R(12,7),R(4,7))); ck(Z==h(-R(12,5),R(8,5)))
axis=s.Matrix([1,4,-4]); ck(all(eq(axis.dot(p),0) for p in (X,Y,Z)))
ck(axis.dot(P)!=0)
for p in (A,B,C,U,V,W): ck(axis.dot(p)!=0)
print(f'第66轮：{n}项精确断言通过；仅核验指定构型。')
