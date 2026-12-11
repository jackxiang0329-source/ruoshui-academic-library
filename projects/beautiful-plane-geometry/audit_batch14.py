"""有限数值回归，不代替一般证明。"""
from math import sqrt, hypot, sin, cos
from itertools import product
def x(l,m):
    return (sqrt((9-l)*(9-m)/5),sqrt((4-l)*(m-4)/5))
def dist(a,b):
    return hypot(a[0]-b[0],a[1]-b[1])
n=0
for i,j,k in product(range(1,13),range(1,13),range(1,9)):
    l1,l2,m1,m2=-i/4,-j/5,4+k/4,7+k/8
    assert abs(dist(x(l1,m1),x(l2,m2))-dist(x(l1,m2),x(l2,m1)))<1e-10
    n+=1
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def Q(p):
    return (p[0]/9,p[1]/4)
def add(a,b,t=1):
    return tuple(x+t*y for x,y in zip(a,b))
for j in range(1,201):
    th=j*.071
    p=(3*cos(th),2*sin(th))
    N=Q(p)
    l=hypot(*N)
    t=(-N[1]/l,N[0]/l)
    ang=.4+j*.001
    u=tuple(-a/l*cos(ang)+b*sin(ang) for a,b in zip(N,t))
    q=add(p,u,-2*dot(u,Q(p))/dot(u,Q(u)))
    qn=Q(q)
    w=add(u,qn,-2*dot(u,qn)/dot(qn,qn))
    assert abs(abs(dot(u,Q(p)))-abs(dot(w,Q(q))))<1e-10
    assert abs(dot(q,Q(q))-1)<1e-10
    n+=2
print(f"第十四批有限回归：{n}次通过")
