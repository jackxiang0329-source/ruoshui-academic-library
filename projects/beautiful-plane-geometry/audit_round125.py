"""Exact rational projective conic and pencil regression; not a general proof."""
from fractions import Fraction as F
from itertools import product
count=0

def check(ok):
    global count
    assert ok, count
    count+=1

def cross(a,b):
    return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def conic(u,v): return u*u,u*v,v*v
params=[(1,t) for t in range(-8,9)]+[(0,1)]
for (u,v),(a,b) in product(params,repeat=2):
    p,q=conic(u,v),conic(a,b)
    l=(b*v,-a*v-b*u,a*u)
    check(any(l) and dot(l,p)==dot(l,q)==0)
    if p==q: check(not any(cross(l,(v*v,-2*u*v,u*u))))
    else: check(not any(cross(l,cross(p,q))))
    check(p[0]*p[2]==p[1]*p[1])
    if p[0]: check(F(p[1],p[0])==F(v,u))
    else: check(p==(0,0,1))
# Desargues pencil restricted to every finite-slope line in a finite grid.
for m,k in product(range(-8,9),repeat=2):
    if (m+k)**2==1 or (m-k)**2==1: continue
    A=C=2*m*k; B=m*m+k*k-1; D=B*B-A*C
    check(D!=0 and D==((m+k)**2-1)*((m-k)**2-1))
    for x,y in params:
        u,v=-B*x-C*y,A*x+B*y
        check(u!=0 or v!=0)
        check((-B*u-C*v,A*u+B*v)==(D*x,D*y))
        f=lambda x,y:x*x-y*y
        h=lambda x,y:(m*x+k*y)**2-y*y
        check(f(x,y)*h(u,v)==f(u,v)*h(x,y))
# Line at infinity: restriction is x^2,y^2; sign reversal is the involution.
for x,y in params:
    u,v=-x,y
    check(x*x*v*v==u*u*y*y)
    check((-u,v)==(x,y))
    check((x*v-y*u==0)==(x==0 or y==0))
# Steiner corresponding lines through A and B: their cross product is on conic.
for a,b,c,d in product(range(-3,4),repeat=4):
    if not c or a*d-b*c==0: continue
    for y,z in params:
        x1,z1=a*y+b*z,c*y+d*z
        X,Y,Z=cross((0,z,-y),(z1,0,-x1))
        check((X,Y,Z)!=(0,0,0))
        check(c*X*Y+d*X*Z-a*Y*Z-b*Z*Z==0)
    # The two center points really arise from the two exceptional parameters.
    check(cross((0,c,d),(0,0,1))==(c,0,0))
    check(cross((0,0,1),(c,0,-a))==(0,c,0))
print(f'round125: {count} exact integer/rational assertions passed')
