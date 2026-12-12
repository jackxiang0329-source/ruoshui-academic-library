"""第51轮：3-4-5三角形的相切、等角共轭及布罗卡构型精确回归。"""
from fractions import Fraction as F
from itertools import combinations

count=0
def ck(test):
    global count
    assert test
    count+=1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,t): return tuple(x*t for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def pt(x,y): return F(x),F(y)
def foot(p,a,b):
    d=sub(b,a)
    return add(a,mul(d,dot(sub(p,a),d)/norm(d)))

# 023：九点圆与内切圆及三个旁切圆。
a,b,c=pt(0,0),pt(4,0),pt(0,3)
N,I=pt(1,F(3,4)),pt(1,1)
rho=F(5,4)
ck(norm(sub(N,I))==(rho-1)**2)
T=pt(1,2)
ck(norm(sub(T,N))==rho**2)
ck(norm(sub(T,I))==1)
for U,r in [(pt(6,6),F(6)),(pt(-2,2),F(2)),(pt(3,-3),F(3))]:
    ck(norm(sub(U,N))==(rho+r)**2)
    X=add(N,mul(sub(U,N),rho/(rho+r)))
    ck(norm(sub(X,N))==rho**2)
    ck(norm(sub(X,U))==r*r)
    ck(cross(sub(X,N),sub(U,N))==0)
    for p,q in [(a,b),(b,c),(c,a)]: ck(norm(sub(U,foot(U,p,q)))==r*r)
for p,q in [(a,b),(b,c),(c,a)]: ck(norm(sub(I,foot(I,p,q)))==1)

# 038、066、067：采用 A=(0,3),B=(0,0),C=(4,0)。
v=[pt(0,3),pt(0,0),pt(4,0)]
x,y,z=[norm(sub(v[(i+1)%3],v[(i+2)%3])) for i in range(3)]
def bary(w):
    return tuple(sum(p[i]*q for p,q in zip(v,w))/sum(w) for i in range(2))
P=bary([2,3,5]); Q=bary([x/2,y/3,z/5]); M=mul(add(P,Q),F(1,2))
ck(P==pt(2,F(3,5)))
ck(Q==pt(F(27,68),F(45,34)))
# 重心权重乘积成比例是等角共轭判据。
for w,t,d in zip([2,3,5],[x/2,y/3,z/5],[x,y,z]): ck(w*t==d)
feet=[]
for p in [P,Q]:
    for i in range(3):
        a,b=v[(i+1)%3],v[(i+2)%3]; X=foot(p,a,b); feet.append(X)
        ck(dot(sub(p,X),sub(b,a))==0)
        ck(cross(sub(X,a),sub(b,a))==0)
        ck(norm(sub(X,M))==F(724741,462400))
ck(len(set(feet))==6)
O=pt(2,F(3,2)); K=bary([x,y,z]); P=bary([x*z,x*y,y*z]); Q=bary([x*y,y*z,z*x]); J=mul(add(O,K),F(1,2))
ck(K==pt(F(18,25),F(24,25)))
ck(P==pt(F(900,769),F(432,769)))
ck(Q==pt(F(576,769),F(1200,769)))
# 每个循环角的余切均为 (a²+b²+c²)/(4面积)=25/12。
for i in range(3):
    A,B,C=v[i],v[(i+1)%3],v[(i+2)%3]
    for u,w in [(sub(B,A),sub(P,A)),(sub(Q,A),sub(C,A))]:
        ck(cross(u,w)>0)
        ck(dot(u,w)/cross(u,w)==F(25,12))
for p in [O,K,P,Q]: ck(norm(sub(p,J))==F(193,400))
for p in [P,Q]: ck(dot(sub(O,p),sub(K,p))==0)
ck(norm(sub(P,O))==norm(sub(Q,O)))
print(f"第51轮精确构型断言：{count}项通过。不是一般定理的独立证明。")
