"""第64轮：极线、五点五切线、布里昂雄、距离比及凯西定理精确回归。"""
import sympy as s
from itertools import combinations
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def v(x,y): return s.Matrix([x,y])
def h(x,y): return s.Matrix([x,y,1])
def eq(a,b): return s.simplify(a-b)==0
def on(p,l): return eq(p.dot(l),0)
def ds(a,b): return s.expand((a-b).dot(a-b))
# 125：自极三角形。
A,B,C,D=h(1,0),h(R(3,5),R(4,5)),h(-1,0),h(0,-1)
P,Q,T=h(3,-4),h(R(1,3),0),h(3,2)
M=s.diag(1,1,-1)
for X in (A,B,C,D): ck(on(X,M*X))
for X,Y,Z in ((P,A,B),(P,C,D),(Q,A,C),(Q,B,D),(T,A,D),(T,B,C)): ck(on(X,Y.cross(Z)))
for X,Y in combinations((P,Q,T),2): ck(on(X,M*Y))
ck(s.det(s.Matrix.hstack(P,Q,T))!=0)
# 126、127：同一椭圆的五点与五切线，评价矩阵满秩。
M=s.diag(R(1,9),R(1,4),-1)
pts=[h(3,0),h(R(9,5),R(8,5)),h(-R(9,5),R(8,5)),h(-R(12,5),-R(6,5)),h(0,-2)]
ls=[M*p for p in pts]
for p,l in zip(pts,ls): ck(on(p,M*p)); ck(on(p,l)); ck(on(l,M.inv()*l))
for ps in (pts,ls):
    for a,b,c in combinations(ps,3): ck(s.det(s.Matrix.hstack(a,b,c))!=0)
    E=s.Matrix([[x*x,y*y,z*z,x*y,x*z,y*z] for x,y,z in ps]); ck(E.rank()==5)
# 131：椭圆外切六边形，含平行边。
M=s.diag(R(1,4),1,-1)
vs=[h(2,R(1,2)),h(0,R(5,4)),h(-R(14,5),R(1,5)),h(-1,-1),h(1,-1),h(2,-R(1,3))]
ls=[vs[i-1].cross(vs[i]) for i in range(6)]
for l in ls: ck(on(l,M.inv()*l))
for a,b,c in combinations(ls,3): ck(s.det(s.Matrix.hstack(a,b,c))!=0)
P=h(R(7,11),-R(2,11))
for i in range(3): ck(on(P,vs[i].cross(vs[i+3])))
# 106：距离比圆的内外分点及角平分线。
A,B,U,V,O,X=v(-1,0),v(1,0),v(R(1,3),0),v(3,0),v(R(5,3),0),v(R(5,3),R(4,3))
for p in (U,V,X): ck(eq(ds(p,A),4*ds(p,B))); ck(eq(ds(p,O),R(16,9)))
ck(eq((U-X).dot(V-X),0)); ck(U+V==2*O)
# 101：四个不同位置、两种半径的内切圆。
ps=[v(1,0),v(0,1),v(-1,0),v(0,-1)]; rs=[1,2,1,2]; cs=[(5-r)*p for r,p in zip(rs,ps)]
for c,r in zip(cs,rs): ck(eq(c.dot(c),(5-r)**2))
t={}
for i,j in combinations(range(4),2):
    d=ds(cs[i],cs[j]); ck(d>(rs[i]+rs[j])**2)
    t[i,j]=s.sqrt(d-(rs[i]-rs[j])**2)
    ck(eq(t[i,j]**2,(5-rs[i])*(5-rs[j])*ds(ps[i],ps[j])))
ck(eq(t[0,2],8)); ck(eq(t[1,3],6)); ck(eq(t[0,2]*t[1,3],t[0,1]*t[2,3]+t[0,3]*t[1,2]))
print(f'第64轮：{n}项精确断言通过；仅核验指定构型。')
