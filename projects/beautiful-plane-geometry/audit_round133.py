"""Exact finite regressions for round 133; not a proof of general theorems."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from functools import reduce
count=0

def check(ok):
    global count
    assert ok, count
    count+=1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def canon(a):
    g=reduce(gcd,a); b=tuple(x//g for x in a)
    return b if next(x for x in b if x)>0 else scale(-1,b)

# 281: exact projective incidences, including points at infinity.
lines=sorted({canon(a) for a in product(range(-1,2),repeat=3) if any(a)})
arrangements=excluded=equal=0
for n in (3,4,5):
    for ls in combinations(lines,n):
        pts={canon(cross(a,b)) for a,b in combinations(ls,2)}
        if len(pts)==1:
            excluded+=1; continue
        ks=[sum(dot(a,p)==0 for a in ls) for p in pts]
        V=len(pts); E=sum(ks); faces=1-V+E
        residue=ks.count(2)-3-sum(k-3 for k in ks if k>=4)
        check(3*V-E-3==residue)
        check(residue>=0 and 2*E-3*faces==residue)
        arrangements+=1; equal+=residue==0

# 282: quadratic form and rank lower-bound counts on noncollinear grid subsets.
grid=list(product(range(3),repeat=2)); pointsets=0
for n in range(3,8):
    for ps in combinations(grid,n):
        hs=[(*p,1) for p in ps]
        ls={canon(cross(a,b)) for a,b in combinations(hs,2)}
        if len(ls)==1: continue
        rows=[[int(dot(a,p)==0) for a in sorted(ls)] for p in hs]
        rs=list(map(sum,rows)); z=[i+1 if i%2 else -i-1 for i in range(n)]
        check(min(rs)>=2 and len(ls)>=n)
        check(all(dot(rows[i],rows[j])==(rs[i] if i==j else 1) for i in range(n) for j in range(n)))
        check(sum(sum(z[i]*rows[i][j] for i in range(n))**2 for j in range(len(ls)))==sum(z)**2+sum((r-1)*v*v for r,v in zip(rs,z))>0)
        pointsets+=1

# 284: incidence graph edge/line counting and exact cubed upper bound.
ls=sorted({canon(cross((*a,1),(*b,1))) for a,b in combinations(grid,2)})
incidence_cases=0
for ps in combinations(grid,5):
    for start in range(len(ls)):
        L=[ls[(start+j)%len(ls)] for j in range(5)]; m=len(ps); n=len(L)
        k=[sum(dot(a,(*p,1))==0 for p in ps) for a in L]
        I=sum(k); e=sum(max(v-1,0) for v in k)
        check(I-n<=e<=I)
        check(I<=n+4*m or (I-n)**3<=32*m*m*n*(n-1))
        incidence_cases+=1

# 289: equal-weight gradient magnitude squared and 120-degree threshold.
units=[((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in (F(i,7) for i in range(-20,21))]+[(F(-1),F(0))]
angle_cases=0
for a,b in combinations(units,2):
    if dot(a,b)==-1: continue
    check(norm(add(a,b))==2+2*dot(a,b))
    check((norm(add(a,b))<=1)==(dot(a,b)<=F(-1,2)))
    angle_cases+=1

# 296: rational complex arithmetic, two circle equations and tangency boundary.
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def div(a,b): return scale(1/norm(b),mul(a,(b[0],-b[1])))
spiral_cases=tangent_cases=0
for a,b,c,d in product([F(-2),F(-1),F(1),F(3)],repeat=4):
    if a==b or c==d: continue
    for f in [(F(0),F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]:
        A=(a,F(0)); B=(b,F(0)); C=scale(c,f); D=scale(d,f)
        q=div(sub(D,C),sub(B,A)); M=div(sub(C,mul(q,A)),sub((F(1),F(0)),q))
        check(add(C,mul(q,sub(M,A)))==M)
        check(M not in (A,B,C,D))
        check((M==(0,0))==(a*d==b*c))
        L1=(a,(c-a*f[0])/f[1]); L2=(b,(d-b*f[0])/f[1])
        check(norm(M)==dot(L1,M)==dot(L2,M))
        spiral_cases+=1; tangent_cases+=M==(0,0)

# 300: active-center nearest point and explicit descent, including endpoint projections.
descent_cases=0
for x,y in product(range(-5,6),range(-4,5)):
    q=(F(x,2),F(y,2)); bs=[(F(-1),F(0)),(F(1),F(0))]
    c=(min(F(1),max(F(-1),q[0])),F(0)); u=sub(c,q)
    if not norm(u): continue
    # Choose radii squared so both terms have common value zero at q.
    rs=[norm(sub(q,b)) for b in bs]
    for t in (F(1,10),F(1,2),F(1),F(3,2),F(19,10)):
        for b,r2 in zip(bs,rs):
            check(dot(sub(q,b),u)<=-norm(u))
            check(norm(sub(add(q,scale(t,u)),b))-r2<=-(2*t-t*t)*norm(u)<0)
        descent_cases+=1
print(f'round133: {count} exact assertions passed')
print(f'arrangements={arrangements}; excluded pencils={excluded}; equality={equal}; pointsets={pointsets}; incidence={incidence_cases}; angles={angle_cases}; spiral={spiral_cases}; tangent={tangent_cases}; descent={descent_cases}')
