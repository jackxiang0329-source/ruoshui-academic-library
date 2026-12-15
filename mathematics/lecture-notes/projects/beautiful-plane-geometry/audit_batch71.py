"""第71轮：六圆交换与七阶直线链的有理数精确回归。"""
from fractions import Fraction as F
from itertools import combinations
n=0
def ck(x):
    global n
    assert x
    n+=1
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def solve(a,b,c,d,e,f):
    z=a*d-b*c
    assert z
    return ((e*d-b*f)/z,(a*f-e*c)/z)
def circle(P,Q,R):
    a,b=solve(*sub(Q,P),*sub(R,P),norm(P)-norm(Q),norm(P)-norm(R))
    return a,b,-norm(P)-dot((a,b),P)
def val(C,P): return norm(P)+dot(C[:2],P)+C[2]
def second(C,D,P):
    assert val(C,P)==val(D,P)==0
    a,b=sub(C[:2],D[:2]); W=(b,-a)
    t=-(2*dot(P,W)+dot(C[:2],W))/norm(W)
    assert t
    return tuple(x+t*y for x,y in zip(P,W))
# 104: four circles, exact inner and outer intersections.
p=[(F(1),F(1)),(F(-1),F(1)),(F(-1),F(-1)),(F(1),F(-1))]
q=[tuple(4*x for x in P) for P in p]
C=[(F(-10),F(0),F(8)),(F(0),F(-10),F(8)),(F(10),F(0),F(8)),(F(0),F(10),F(8))]
K=(F(7,5),F(1,5))
def inv(P):
    W=sub(P,K); return tuple(x/norm(W) for x in W)
P=list(map(inv,p));Q=list(map(inv,q))
ck(len(set(p+q))==8);ck(len(set(P+Q))==8)
for i in range(4):
    j=(i+1)%4
    for X in (p[i],q[i]): ck(val(C[i],X)==0);ck(val(C[j],X)==0)
    ck(dot(K,P[i])==-F(1,2));ck(norm(q[i])==32)
    # Circle C[j] is carried to an ordinary circle, not a line.
    ck(val(C[j],K)!=0)
    D=circle(P[i],P[j],Q[i]);ck(val(D,Q[j])==0)
D=circle(*Q[:3]);ck(all(val(D,X)==0 for X in Q))
# 027/216/262: seven nonparallel rational lines y=m*x+b.
L=[(F(m),F(b)) for m,b in [(0,0),(1,2),(-2,3),(3,-1),(-1,-3),(2,5),(5,7)]]
pts={};cs={}
for i,j in combinations(range(7),2):
    m,b=L[i];M,B=L[j];x=(B-b)/(m-M);pts[i,j]=(x,m*x+b)
ck(len(set(pts.values()))==21)
for k in range(3,8):
    for S in combinations(range(7),k):
        subsets=list(combinations(S,k-1))
        if k%2:
            X=[pts[T] for T in subsets];ck(len(set(X))==k)
            ck(all(det(sub(B,A),sub(D,A))!=0 for A,B,D in combinations(X,3)))
            C0=circle(*X[:3]);cs[S]=C0
            for A in X: ck(val(C0,A)==0)
        else:
            A,B=subsets[:2];T=tuple(sorted(set(A)&set(B)))
            P0=pts[T];X=second(cs[A],cs[B],P0);pts[S]=X
            ck(X!=P0)
            for A in subsets: ck(val(cs[A],X)==0)
            for A,B in combinations(subsets,2):
                T=tuple(sorted(set(A)&set(B)));Y=pts[T]
                ck(cs[A]!=cs[B]);ck(Y!=X)
                for D in subsets:
                    if D!=A and D!=B: ck(val(cs[D],Y)!=0)
            if k==4:
                for m,b in (L[i] for i in S): ck(X[1]!=m*X[0]+b)
print(f'第71轮：{n}项精确断言通过；仅核验指定构型。')
