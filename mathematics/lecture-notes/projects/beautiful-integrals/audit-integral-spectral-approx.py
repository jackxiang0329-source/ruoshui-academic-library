from fractions import Fraction as F
from itertools import product
from collections import Counter
import mpmath as m
m.mp.dps=50
C=Counter(); worst=m.mpf(0)
def ck(tag,ok):
    assert ok,tag
    C[tag]+=1
def eq(tag,a,b):
    global worst
    e=abs(a-b)/max(1,abs(b)); assert e<m.mpf('1e-40'),(tag,e)
    worst=max(worst,e); C[tag]+=1
# Kernel k(x,y)=xy on [0,1]; exact piecewise mean compression.
for n in range(1,17):
    means=[F(2*j+1,2*n) for j in range(n)]
    v=sum(x*x for x in means)/n
    defect=F(1,3)-v
    ck('trace defect',defect==F(1,12*n*n))
    hs=F(1,9)-v*v
    ck('kernel projection error',hs==defect*(F(1,3)+v))
    ck('trace norm bound squared',defect*(F(1,3)+3*v)<=4*F(1,3)*defect)
# Noncommuting positive matrices, orthogonal coordinate compression.
for j in range(1,7):
    B=m.matrix([[1,j,0],[0,1,2],[1,0,1]])
    T=B*B.T
    P=m.diag([1,1,0]); S=P*T*P
    for lam in map(m.mpf,['.1','1','3']):
        A=T+lam*m.eye(3); f=m.matrix([1,-2,j]); u=m.lu_solve(A,f)
        v=m.matrix(list(m.lu_solve(A[:2,:2],f[:2]))+[0]); e=u-v; r=f-A*v
        gap=(f.T*e)[0]
        eq('Galerkin energy gap',gap,(e.T*A*e)[0])
        eq('Galerkin residual identity',gap,(r.T*m.lu_solve(A,r))[0])
        ck('Galerkin residual bound',gap<=m.norm(r)**2/lam+m.mpf('1e-45'))
        ck('Galerkin lower bound',gap>=-m.mpf('1e-45'))
# Exact enumeration for a finite feature distribution with probabilities 1/2.
for a,b in [(1,2),(2,3),(3,5)]:
    z=[(F(a),F(1)),(F(1),F(-b))]
    outer=lambda v: [x*y for x in v for y in v]
    z=list(map(outer,z)); mean=[(x+y)/2 for x,y in zip(*z)]
    sq=lambda v:sum(x*x for x in v)
    var=(sq(z[0])+sq(z[1]))/2-sq(mean)
    for n in range(1,7):
        err=F(0)
        for sample in product(range(2),repeat=n):
            avg=[sum(z[i][j] for i in sample)/n for j in range(4)]
            err+=sq([x-y for x,y in zip(avg,mean)])/2**n
        ck('empirical covariance exact MSE',err==var/n)
print(dict(C));print('total',sum(C.values()),'max normalized residual',m.nstr(worst,15))
