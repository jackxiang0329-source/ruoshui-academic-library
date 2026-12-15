"""第63轮：蝴蝶定理、卡诺定理及九点网格的精确构型回归。"""
import sympy as s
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
# 011: 一条割线竖直的精确蝴蝶构型。
O,M=v(0,3),v(0,0)
A,B,C,D=v(0,8),v(0,-2),v(-R(16,13),-R(24,13)),v(4,6)
P,Q,X,Y=v(-4,0),v(4,0),v(-1,0),v(1,0)
for T in (A,B,C,D,P,Q): ck(eq(ds(T,O),25))
for T,U,V in ((M,A,B),(M,C,D),(X,A,C),(Y,B,D)):
    ck(eq(cross(T-U,V-U),0)); ck((T-U).dot(T-V)<0)
ck(X+Y==2*M); ck(P+Q==2*M); ck(eq(ds(X,M),ds(Y,M)))
# 024: 钝角三角形外心的有向垂距。
A,B,C=v(0,2),v(-3,0),v(3,0)
O=v(0,-R(5,4)); D,E,F=v(0,0),v(R(3,2),1),v(-R(3,2),1)
for T in (A,B,C): ck(eq(ds(T,O),R(169,16)))
for T,U,V in ((D,B,C),(E,C,A),(F,A,B)):
    ck(eq(cross(T-U,V-U),0)); ck(eq((O-T).dot(V-U),0))
ck(O[1]<0); ck(eq(ds(O,E),R(117,16))); ck(eq(ds(O,F),R(117,16)))
r=6/(3+s.sqrt(13)); ck(eq(-R(5,4)+3*s.sqrt(13)/2,R(13,4)+r))
# 267: 两个垂足在延长线上。
A,B,C=v(0,3),v(0,0),v(4,0); P=v(5,4)
D,E,F=v(5,0),v(R(68,25),R(24,25)),v(0,4)
for T,U,V in ((D,B,C),(E,C,A),(F,A,B)):
    ck(eq(cross(T-U,V-U),0)); ck(eq((P-T).dot(V-U),0))
ck((D-B).dot(D-C)>0); ck((F-A).dot(F-B)>0); ck((E-C).dot(E-A)<0)
a,b,c=ds(B,D)-ds(D,C),ds(C,E)-ds(E,A),ds(A,F)-ds(F,B)
ck(a==24);ck(b==-9);ck(c==-15);ck(a+b+c==0)
# 292: 两组平行线在射影平面形成九个互异有限交点。
x,y,z=s.symbols('x y z'); L=[y-i*z for i in range(3)]; N=[x-y/3-R(3,2)*j*z for j in range(3)]
F=s.prod(L); G=s.prod(N)
pts=[(R(3,2)*j+R(i,3),i,1) for i in range(3) for j in range(3)]
ck(len(set(pts))==9)
for i in range(3):
    for j in range(3):
        sub=dict(zip((x,y,z),pts[3*i+j]));ck(eq(L[i].subs(sub),0));ck(eq(N[j].subs(sub),0));ck(eq((F+G).subs(sub),0))
for i in range(3): ck(N[i].subs({x:1,y:0,z:0})!=0);ck(L[i].subs({x:1,y:3,z:0})!=0)
mon=[x**i*y**j*z**(3-i-j) for i in range(4) for j in range(4-i)]
mat=s.Matrix([[m.subs(dict(zip((x,y,z),p))) for m in mon] for p in pts])
ck(mat[:8,:].rank()==8);ck(mat.rank()==8)
print(f'第63轮：{n}项精确断言通过；仅核验指定构型。')
