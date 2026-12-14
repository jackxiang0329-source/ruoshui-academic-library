"""Exact integer-parameter Cauchy--Laguerre regression."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod

counts = {}
def check(name, ok):
    assert ok, name
    counts[name] = counts.get(name, 0) + 1

def parity(p):
    return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def moment(a,b,i,j):
    return F(factorial(a+i-1)*factorial(b+j-1),a+b+i+j-1)

def expanded(a,b,p,q):
    # Expand the three alternating determinants before integrating each pair.
    n=len(p); perms=list(permutations(range(n)))
    return sum(parity(r)*parity(s)*parity(t)*prod(moment(a,b,p[r[i]],q[s[t[i]]]) for i in range(n)) for r,s,t in product(perms,repeat=3))

def closed(a,b,p,q):
    n=len(p)
    return F(factorial(n)**2*prod(factorial(a+i-1) for i in p)*prod(factorial(b+j-1) for j in q)*prod((p[j]-p[i])*(q[j]-q[i]) for i in range(n) for j in range(i+1,n)),prod(a+b-1+i+j for i in p for j in q))

for n,a,b in product(range(1,4),range(1,4),range(1,4)):
    z=tuple(range(n)); one=z[:-1]+(n,); two=z[:-1]+(n+1,)
    eleven=z[:-2]+(n-1,n) if n>=2 else None
    parts=[z,one,two]+([eleven] if eleven else [])
    Z=expanded(a,b,z,z)
    check('normalization',Z==closed(a,b,z,z)>0)
    for p,q in product(parts,repeat=2):
        check('Schur mixed moment',expanded(a,b,p,q)==closed(a,b,p,q))
    for u,v in product(range(3),repeat=2):
        check('determinant tilt',expanded(a,b,tuple(i+u for i in z),tuple(i+v for i in z))==closed(a+u,b+v,z,z))
    h=n*(a+b+n-2); D=a+b+2*n-3
    X=expanded(a,b,one,z)/Z; Y=expanded(a,b,z,one)/Z
    XY=expanded(a,b,one,one)/Z
    X2=(expanded(a,b,two,z)+(expanded(a,b,eleven,z) if eleven else 0))/Z
    Y2=(expanded(a,b,z,two)+(expanded(a,b,z,eleven) if eleven else 0))/Z
    C=XY-X*Y
    check('trace means',X==F(n*(a+n-1)*(a+b+n-2),D+1) and X+Y==h)
    check('trace covariance',C==X*Y/F(D*(D+2))>0)
    check('trace variances',X2-X*X==X-C and Y2-Y*Y==Y-C)
    check('total trace second moment',X2+2*XY+Y2==h*(h+1))
    UV=XY/F(h*(h+1)); U=X/h; V=Y/h
    check('fixed trace covariance',UV-U*V==-U*V*F(D*(D+2)-h,(h+1)*D*(D+2))<0)
    check('fixed trace identity',X2/F(h*(h+1))+UV==U)
    if n==1:
        check('beta special case',U==F(a,a+b) and X2/F(h*(h+1))==F(a*(a+1),(a+b)*(a+b+1)))
print(counts)
print(f'{sum(counts.values())} exact rational assertions passed')
