"""Exact finite regressions for 245, 248, 250, 251, 258, 259; not a proof."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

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

# Coordinates (x,y) represent (x,sqrt(3)*y), preserving rational arithmetic.
def dot3(a,b): return a[0]*b[0]+3*a[1]*b[1]
def norm3(a): return dot3(a,a)
U=[(F(1),F(0)),(F(-1,2),F(1,2)),(F(-1,2),F(-1,2))]
grid=list(product(range(-1,2),repeat=2))
for pts in combinations(grid,3):
    d2=max(norm3(sub(a,b)) for a,b in combinations(pts,2))
    for t in [F(-1,2),F(0),F(1,3),F(2)]:
        a=(1-3*t*t)/(1+3*t*t); b=2*t/(1+3*t*t)
        us=[(a*x-3*b*y,b*x+a*y) for x,y in U]
        bounds=[(min(dot3(u,p) for p in pts),max(dot3(u,p) for p in pts)) for u in us]
        ms=[(lo+hi)/2 for lo,hi in bounds]; bar=sum(ms)/3
        c=scale(F(2,3),tuple(sum(m*u[i] for m,u in zip(ms,us)) for i in range(2)))
        for u,(lo,hi),m in zip(us,bounds,ms):
            check(dot3(u,c)==m-bar)
            check((hi-lo)**2<=d2)
            for p in pts:
                check(2*max(F(0),abs(dot3(u,sub(p,c)))-abs(bar))<=hi-lo)

# Reuleaux arc: use rational circle parametrization and exact disk predicates.
e=(F(1),F(0)); f=(F(1,2),F(1,2))
for j in range(-100,101):
    t=F(j,50); u=((1-3*t*t)/(1+3*t*t),2*t/(1+3*t*t))
    check(norm3(u)==1)
    check((norm3(sub(u,e))<=1 and norm3(sub(u,f))<=1)==(dot3(u,e)>=F(1,2) and dot3(u,f)>=F(1,2)))
    # Sector between e and f, inclusive.
    check((dot3(u,e)>=F(1,2) and dot3(u,f)>=F(1,2))==(u[1]>=0 and u[0]>=u[1] and u[0]>0))

# Third harmonic support curve: opposite support and curvature centers.
for j in range(-30,31):
    t=F(j,11); a=(1-t*t)/(1+t*t); b=2*t/(1+t*t)
    for eps in [F(-1,20),F(0),F(1,20)]:
        def data(x,y):
            u=(x,y); v=(-y,x); c3=4*x**3-3*x; s3=3*y-4*y**3
            h=1+eps*c3; hp=-3*eps*s3; rho=1-8*eps*c3
            X=add(scale(h,u),scale(hp,v)); return X,rho,sub(X,scale(rho,u))
        X,r,C=data(a,b); Y,s,D=data(-a,-b)
        check(r>0 and s>0 and r+s==2)
        check(sub(X,Y)==(2*a,2*b) and C==D)

# Unit-distance graph on every nonempty subset of a 3x3 grid.
for mask in range(1,1<<len(grid)):
    pts=[p for i,p in enumerate(grid) if mask>>i&1]; n=len(pts)
    ds=[sum(norm(sub(p,q))==1 for q in pts) for p in pts]; m=sum(ds)//2
    check(sum(ds)==2*m)
    check(sum(d*(d-1)//2 for d in ds)<=n*(n-1))
    check(4*m*m-2*n*m-2*n*n*(n-1)<=0)

# Midpoint iteration: exact energy contraction for n=3,4,6.
rng=Random(131)
for n,q in [(3,F(1,4)),(4,F(1,2)),(6,F(3,4))]:
    for _ in range(50):
        z=[tuple(F(rng.randint(-10,10)) for _ in range(2)) for j in range(n)]
        G=tuple(sum(p[i] for p in z)/n for i in range(2)); E0=sum(norm(sub(p,G)) for p in z)
        for t in range(1,9):
            z=[scale(F(1,2),add(z[j],z[(j+1)%n])) for j in range(n)]
            check(tuple(sum(p[i] for p in z)/n for i in range(2))==G)
            check(sum(norm(sub(p,G)) for p in z)<=E0*q**t)

# Explicit triangular mesh, exhaustive admissible colorings for N<=3.
# Mesh coordinates (i,j) correspond to (i/N,j/N,1-(i+j)/N).
colorings=0
for N in range(1,4):
    pts=[(i,j) for i in range(N+1) for j in range(N+1-i)]
    faces=[((i,j),(i+1,j),(i,j+1)) for i in range(N) for j in range(N-i)]
    faces += [((i+1,j),(i,j+1),(i+1,j+1)) for i in range(N-1) for j in range(N-1-i)]
    check(len(faces)==N*N)
    choices=[tuple(k for k,v in enumerate((i,j,N-i-j)) if v>0) for i,j in pts]
    for labels in product(*choices):
        lab=dict(zip(pts,labels)); check(sum(len({lab[p] for p in face})==3 for face in faces)%2==1)
        colorings+=1
print(f'round131: {count} exact assertions passed; admissible mesh colorings={colorings}')
