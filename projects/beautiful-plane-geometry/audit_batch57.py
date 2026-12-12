"""第57轮：平行体、截面传输及差体的精确构型回归。"""
import sympy as s
from itertools import product
R=s.Rational
n=0
def ck(t):
    global n
    assert bool(t)
    n+=1
def eq(a,b): return s.simplify(a-b)==0
def v(x,y): return s.Matrix([x,y])
def cross(a,b): return s.det(s.Matrix.hstack(a,b))
def area(pts): return abs(sum(cross(a,b) for a,b in zip(pts,pts[1:]+pts[:1])))/2
# 158: 3-4-5三角形的边带、外法线及扇形。
P=[v(0,0),v(4,0),v(0,3)]; t=R(1,2)
lengths=[]; normals=[]
for a,b in zip(P,P[1:]+P[:1]):
    d=b-a; l=s.sqrt(d.dot(d)); u=v(d[1],-d[0])/l
    lengths.append(l); normals.append(u)
    ck(eq(u.dot(u),1)); ck(eq(u.dot(d),0)); ck(eq(area([a,b,b+t*u,a+t*u]),t*l))
    for x in P: ck(u.dot(x-a)<=0)
ck(lengths==[4,5,3]); ck(normals==[v(0,-1),v(R(3,5),R(4,5)),v(-1,0)])
ck(eq(area(P),6)); ck(eq(sum(lengths),12)); ck(eq(sum(t*l for l in lengths),6))
ck(eq(area(P)+t*sum(lengths)+s.pi*t*t,12+s.pi/4))
# 160: 面积归一化的轴平行矩形；截面传输和严格面积亏量。
lam=s.symbols('lam', real=True); x=s.symbols('x', real=True)
f,g=R(1,2),s.Integer(1); T=x/2
ck(eq(2*f,1)); ck(eq(g,1)); ck(eq(f*x,g*T)); ck(eq(s.diff(T,x),f/g))
z=(1-lam)*x+lam*T
width=2-lam; height=(1-lam)*f+lam*g
ck(eq(z.subs(x,2),width)); ck(eq(s.diff(z,x),1-lam+lam*f/g))
ck(eq(width*height,1+lam*(1-lam)/2))
ck(eq(width*height-1,lam*(1-lam)*s.integrate((f-g)**2/g,(x,0,2))))
ck(eq(z.subs({x:1,lam:R(1,2)}),R(3,4))); ck(eq((width*height).subs(lam,R(1,2)),R(9,8)))
# 165: 正方形及标准三角形的差体面积与交叠函数。
Q=[v(-R(1,2),-R(1,2)),v(R(1,2),-R(1,2)),v(R(1,2),R(1,2)),v(-R(1,2),R(1,2))]
D=[v(1,0),v(0,1),v(-1,1),v(-1,0),v(0,-1),v(1,-1)]
ck(eq(area(Q),1)); ck(eq(area([2*p for p in Q]),4*area(Q)))
K=[v(0,0),v(1,0),v(0,1)]
ck(eq(area(D),6*area(K)))
ck({tuple(a-b) for a,b in product(K,repeat=2)}=={tuple(p) for p in D}|{(0,0)})
for i,j in product(range(-3,4),repeat=2):
    x,y=R(i,3),R(j,3); p=max(abs(x),abs(y),abs(x+y))
    h=1+min(0,x+y)-max(0,x)-max(0,y)
    ck(eq(h,1-p))
    overlap=max(s.Integer(0),h)**2/2
    ck(eq(overlap,max(s.Integer(0),1-p)**2/2))
    q=max(abs(x),abs(y))
    ck((1-abs(x))*(1-abs(y)) >= (1-q)**2)
r=s.symbols('r', real=True)
ck(eq(s.integrate((1-r)**2*2*r,(r,0,1)),R(1,6)))
print(f'第57轮：{n}项精确断言通过；仅验证指定构型及有限样例。')
