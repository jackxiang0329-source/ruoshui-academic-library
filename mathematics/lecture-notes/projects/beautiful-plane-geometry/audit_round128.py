"""Finite exact regressions for 188, 194, 195, 199 and 200; not a proof."""
from fractions import Fraction as F
from itertools import combinations

count = 0
def check(ok):
    global count
    assert ok, count
    count += 1

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return dot(a,a)
def foot(p,a,b):
    v=sub(b,a)
    return add(a,scale(F(dot(sub(p,a),v),norm(v)),v))

# Isosceles boundary with R=1 and rational u=sin(A/2).
for j in range(1,100):
    u=F(j,100); r=2*u*(1-u); k=abs(2*u-1)
    s2=4*(1+u)**2*(1-u*u)
    check(1-2*r==k*k)
    check(s2==2+10*r-r*r-2*(2*u-1)**3)
    check(abs(s2-(2+10*r-r*r))==2*k**3)

# Rational planar triangles, including acute, obtuse and right cases.
grid=[(x,y) for x in range(-2,3) for y in range(-2,3)]
for a,b,c in combinations(grid,3):
    orient=cross(sub(b,a),sub(c,a))
    if not orient: continue
    d,e,f=foot(a,b,c),foot(b,c,a),foot(c,a,b)
    ca,cb,cc=dot(sub(b,a),sub(c,a)),dot(sub(c,b),sub(a,b)),dot(sub(a,c),sub(b,c))
    x,y,z=norm(sub(b,c)),norm(sub(c,a)),norm(sub(a,b))
    check(norm(sub(e,f))*y*z==x*ca*ca)
    check(norm(sub(f,d))*z*x==y*cb*cb)
    check(norm(sub(d,e))*x*y==z*cc*cc)
    check(cross(sub(e,d),sub(f,d))*x*y*z==2*orient*ca*cb*cc)
    check((cross(sub(e,d),sub(f,d))==0)==(ca*cb*cc==0))

# Circumcircle R=1: Brocard-axis Gram identities and determinant.
pts=[(F(1-t*t,1+t*t),F(2*t,1+t*t)) for t in range(-6,7)]+[(F(-1),F(0))]
for a,b,c in combinations(pts,3):
    if cross(sub(b,a),sub(c,a))<0: b,c=c,b
    x,y,z=norm(sub(b,c)),norm(sub(c,a)),norm(sub(a,b)); s=x+y+z
    k=scale(1/s,add(add(scale(x,a),scale(y,b)),scale(z,c)))
    v,w=sub(scale(x,a),scale(y,b)),sub(scale(y,b),scale(z,c))
    check(dot(k,v)==x-y and dot(k,w)==y-z)
    check(cross(v,w)>0)
    check(norm(k)==1-3*x*y*z/(s*s))

# Cyclic quadrilaterals: squared chord products and radius formula.
# Squaring ab+cd gives a²b²+c²d²+2abcd; the same applies to
# the other two pairings. Recover abcd exactly by rational square root.
from math import isqrt
for a,b,c,d in combinations(pts,4):
    # cyclic order for this parameterization, with (-1,0) at the end
    area2=abs(cross(a,b)+cross(b,c)+cross(c,d)+cross(d,a))
    A,B,C,D=[norm(sub(p,q)) for p,q in [(a,b),(b,c),(c,d),(d,a)]]
    v=A*B*C*D
    root=F(isqrt(v.numerator),isqrt(v.denominator))
    if root*root!=v: continue
    check((A*B+C*D+2*root)*norm(sub(a,c))==4*area2*area2)
    check((A*B+C*D+2*root)*(A*C+B*D+2*root)*(A*D+B*C+2*root)==16*area2**4)
print(f'round128: {count} exact assertions passed')
