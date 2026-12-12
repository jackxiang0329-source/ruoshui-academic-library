"""第61轮：弧中点、重心内心、博特马正方形及三着色构型精确回归。"""
from fractions import Fraction as F
from itertools import combinations
n=0
def ck(t):
    global n
    assert t
    n+=1
def p(x,y): return F(x),F(y)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,t): return tuple(x*t for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def ds(a,b): return norm(sub(a,b))
def J(a): return -a[1],a[0]
def mid(a,b): return mul(add(a,b),F(1,2))
# 203、215：同一个3-4-5三角形。
A,B,C=p(0,3),p(0,0),p(4,0)
I,M,O,G=p(1,1),p(2,-1),p(2,F(3,2)),p(F(4,3),1)
for x in (A,B,C,M): ck(ds(x,O)==F(25,4))
for x in (I,B,C): ck(ds(x,M)==5)
ck(mid(B,C)[0]==M[0]); ck(cross(sub(I,A),sub(M,A))==0)
ck(dot(sub(I,A),sub(I,M))<0)
ck(G==mul(add(add(A,B),C),F(1,3)))
for a,b,c in ((A,B,C),(B,C,A),(C,A,B)):
    ck(cross(sub(G,a),sub(mid(b,c),a))==0)
    ck(cross(sub(I,a),sub(b,a))**2==norm(sub(b,a)))
ck(ds(G,I)==F(1,9))
a,b,c=4,5,3;s=F(a+b+c,2);R=F(5,2);r=F(1)
ck(ds(G,I)==F(2,9)*(a*a+b*b+c*c)-F(a**3+b**3+c**3,6*s)-2*R*r)
# 213：图示构型和多个非共线构型，验证固定中点及辅助平行四边形。
A,B=p(0,0),p(3,0); Z=p(0,-3); M=p(F(3,2),F(-3,2))
for C in (p(F(6,5),F(3,2)),p(-1,2),p(4,-2),p(2,4)):
    U=add(A,J(sub(A,C))); V=sub(B,J(sub(B,C)))
    U1=add(C,J(sub(A,C))); V1=sub(C,J(sub(B,C)))
    for P in ((C,A,U,U1),(C,B,V,V1)):
        edges=[sub(y,x) for x,y in zip(P,P[1:]+P[:1])]
        ck(all(norm(e)==norm(edges[0]) for e in edges));ck(all(dot(e,f)==0 for e,f in zip(edges,edges[1:]+edges[:1])))
    ck(mid(U,V)==M);ck(sub(Z,U)==sub(V,B));ck(mid(B,Z)==M)
    ck(dot(sub(A,B),sub(A,Z))==0);ck(ds(A,B)==ds(A,Z))
# 152：五边形三角剖分，每个三角形都有唯一的守卫色。
P={'A':p(0,0),'B':p(4,0),'C':p(4,3),'D':p(2,F(8,5)),'E':p(0,3)}
col={'A':0,'B':1,'C':0,'D':2,'E':1}
def area2(names):
    pts=[P[x] for x in names]
    return sum(cross(x,y) for x,y in zip(pts,pts[1:]+pts[:1]))
tri=['ABD','BCD','ADE']
for t in tri:
    ck(len({col[x] for x in t})==3);ck(area2(t)>0);ck('D' in t)
ck(sum(area2(t) for t in tri)==area2('ABCDE'));ck(sum(c==2 for c in col.values())==1)
print(f'第61轮：{n}项精确断言通过；仅核验指定构型。')
