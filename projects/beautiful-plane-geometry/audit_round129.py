"""Exact finite regression for 204, 209, 216, 220; not a proof."""
from fractions import Fraction as F
from itertools import combinations, product
count=0

def check(ok):
    global count
    assert ok, count
    count+=1

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def foot(p,a,b):
    v=sub(b,a); t=F(dot(sub(p,a),v),norm(v))
    return tuple(x+t*y for x,y in zip(a,v))

def det3(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))

# Schiffler candidate, evaluated independently via determinants of centers.
for x,y,z in product(range(1,13),repeat=3):
    p=x+y+z; a,b,c=y+z,z+x,x+y
    S=tuple(F(l*t,p+t) for l,t in [(a,x),(b,y),(c,z)])
    O=(a*a*(b*b+c*c-a*a),b*b*(c*c+a*a-b*b),c*c*(a*a+b*b-c*c))
    check(det3((1,1,1),O,S)==0)
    for i in range(3):
        l,m,n=(a,b,c)[i:]+(a,b,c)[:i]
        M=(-l*l,m*(m+n),n*(m+n)); G=(l,m+2*p,n+2*p)
        check(det3(M,G,S[i:]+S[:i])==0)

# Unit-circle pedal area, including points on the circle and at O.
pts=[(F(1-t*t,1+t*t),F(2*t,1+t*t)) for t in range(-3,4)]+[(F(-1),F(0))]
queries=pts+[(F(x,2),F(y,2)) for x,y in product(range(-3,4),repeat=2)]
for a,b,c in combinations(pts,3):
    orig=cross(sub(b,a),sub(c,a))
    for P in queries:
        d,e,f=foot(P,b,c),foot(P,c,a),foot(P,a,b)
        check(4*cross(sub(e,d),sub(f,d))==(1-norm(P))*orig)

# Rational five-line Miquel constructions, with nondegenerate cases filtered.
def inter(l,m):
    t,b=l; u,c=m; x=F(c-b,t-u); return x,t*x+b

def circle(a,b,c):
    u,v=sub(b,a),sub(c,a); q,r=norm(a)-norm(b),norm(a)-norm(c)
    d=cross(u,v)
    if not d: return None
    A=F(q*v[1]-r*u[1],d); B=F(u[0]*r-v[0]*q,d)
    return A,B,-norm(a)-A*a[0]-B*a[1]

def power(C,p): return norm(p)+C[0]*p[0]+C[1]*p[1]+C[2]

def other(C,D,p):
    v=(C[1]-D[1],D[0]-C[0]); t=-F(2*dot(p,v)+dot(C[:2],v),norm(v))
    return tuple(x+t*y for x,y in zip(p,v))

valid=0; excluded=0
for bs in product(range(-2,3),repeat=4):
    lines=list(zip(range(-2,3),(0,)+bs))
    P={(i,j):inter(lines[i],lines[j]) for i,j in combinations(range(5),2)}
    if len(set(P.values()))!=10: excluded+=1; continue
    C={ijk:circle(*(P[ij] for ij in combinations(ijk,2))) for ijk in combinations(range(5),3)}
    M={}
    for i,j,k,l in combinations(range(5),4):
        q=other(C[i,j,k],C[i,j,l],P[i,j]); M[i,j,k,l]=q
        check(q!=P[i,j] and all(power(C[t],q)==0 for t in combinations((i,j,k,l),3)))
    vals=list(M.values())
    if len(set(vals))!=5 or any(cross(sub(b,a),sub(c,a))==0 for a,b,c in combinations(vals,3)):
        excluded+=1; continue
    # 027 implies each M is off its four lines; verify eight points in both groups.
    for fixed,cycle in [(4,(0,1,2,3)),(3,(0,1,2,4))]:
        p=[P[tuple(sorted((fixed,i)))] for i in cycle]
        q=[M[tuple(sorted((fixed,cycle[i-1],cycle[i],cycle[(i+1)%4])))] for i in range(4)]
        check(len(set(p+q))==8)
    cir=circle(*vals[:3]); check(all(power(cir,q)==0 for q in vals))
    valid+=1
assert valid>0

# Bankoff radius expression for all positive integer radius pairs.
for a,b in product(range(1,31),repeat=2):
    R=a+b; rho=F(a*b*R,a*a+a*b+b*b)
    check(F(1,rho)==F(1,a)+F(1,b)-F(1,R))
    check(F(a*b*rho,R+rho)==F(a*b,R)**2)
print(f'round129: {count} exact assertions passed; five-line valid={valid}, excluded={excluded}')
