"""第65轮：调和分割、极线、射影线束与帕斯卡逆命题构型回归。"""
import sympy as s
from itertools import combinations
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def h(x,y): return s.Matrix([x,y,1])
def meet(a,b,c,d):
    p=a.cross(b).cross(c.cross(d))
    return p/p[2]
def eq(a,b): return s.simplify(a-b)==0
def cr(a,b,p,u): return (p-a)*(u-b)/((p-b)*(u-a))
# 121
A,B,C,D=h(0,0),h(4,0),h(3,3),h(1,2)
P,Q,T,U=h(-3,0),h(R(8,5),R(8,5)),h(R(12,5),R(24,5)),h(R(6,5),0)
for a,b,c in combinations((A,B,C,D),3): ck(s.det(s.Matrix.hstack(a,b,c))!=0)
for a,b,c,d,x in ((A,B,C,D,P),(A,C,B,D,Q),(A,D,B,C,T),(Q,T,A,B,U)): ck(meet(a,b,c,d)==x)
ck(cr(A[0],B[0],P[0],U[0])==-1)
# 122: 互反极线及无穷远共轭点。
M=s.diag(1,1,-R(9,4)); A,B,P,U=h(-R(3,2),0),h(R(3,2),0),h(R(5,2),0),h(R(9,10),0)
for x in (A,B,h(R(9,10),R(6,5)),h(R(9,10),-R(6,5))): ck(x.dot(M*x)==0)
ck(P.dot(M*U)==0); ck(cr(A[0],B[0],P[0],U[0])==-1)
for y in (R(6,5),-R(6,5)):
    T=h(R(9,10),y); ck(P.dot(M*T)==0); ck(U.dot(M*T)!=0)
O=h(0,0); inf=s.Matrix([1,0,0]); ck(O.dot(M*inf)==0); ck(O.cross(M*O)==s.zeros(3,1))
# 132: 椭圆上的对应线束；有限斜率和两个特殊参数。
A,B=h(-2,0),h(2,0); M=s.diag(R(1,4),1,-1)
for x,y in ((-R(6,5),R(4,5)),(0,1),(R(6,5),-R(4,5)),(0,-1),(R(6,5),R(4,5))):
    X=h(x,y); m=s.sympify(y)/(x+2); q=s.sympify(y)/(x-2)
    ck(X.dot(M*X)==0); ck(eq(m*q,-R(1,4)))
    ck(meet(A,X,B,X)==X)
J=s.Matrix([[0,-1],[4,0]]); ck(J.det()!=0); ck(J*s.Matrix([0,1])==s.Matrix([-1,0])); ck(J*s.Matrix([1,0])==s.Matrix([0,4]))
ck(A.dot(M*A)==0); ck(B.dot(M*B)==0)
# 130: 非圆椭圆、三个有限帕斯卡点和三次式分解。
A,B,C,D,E,F=[h(*p) for p in ((3,0),(-R(9,5),R(8,5)),(-R(12,5),-R(6,5)),(R(9,5),R(8,5)),(0,-2),(R(12,5),-R(6,5)))]
M=s.diag(R(1,9),R(1,4),-1)
for p in (A,B,C,D,E,F): ck(p.dot(M*p)==0)
for a,b,c in combinations((A,B,C,D,E,F),3): ck(s.det(s.Matrix.hstack(a,b,c))!=0)
X,Y,Z=[meet(*q) for q in ((A,B,D,E),(B,C,E,F),(C,D,F,A))]
ck(X==h(R(9,7),R(4,7))); ck(Y==h(-R(36,13),-R(38,13))); ck(Z==h(R(24,5),R(18,5)))
ck(s.det(s.Matrix.hstack(X,Y,Z))==0)
x,y,z=s.symbols('x y z'); V=s.Matrix([x,y,z]); line=lambda a,b:a.cross(b).dot(V)
P=s.prod(line(a,b) for a,b in ((A,B),(C,D),(E,F))); Q=s.prod(line(a,b) for a,b in ((B,C),(D,E),(F,A)))
L=line(X,Y); H=V.dot(M*V); k,c=s.symbols('k c'); sol=s.solve(s.Poly(P-k*Q-c*L*H,x,y,z).coeffs(),(k,c)); ck(bool(sol)); ck(sol[k]!=0); ck(sol[c]!=0); ck(eq((P-k*Q-c*L*H).subs(sol),0))
print(f'第65轮：{n}项精确断言通过；仅核验指定构型。')
