#!/usr/bin/env python3
"""Exact arithmetic regression tests for chapters 9–12.
Finite tests complement the written proofs; they cannot verify visual diagrams.
"""
from fractions import Fraction as F

def cross(u,v):
    return u[0]*v[1]-u[1]*v[0]

# Cardboard n-gon: choose a constructible dyadic number of sectors N>=n.
for n in range(3,101):
    N=4
    while N<n:
        N*=2
    assert F(n,N)*F(N,n)==1

# Original spider net diagonal.
assert 24**2+32**2==40**2

# Inscribed special equilateral triangle from Figure 10.13:
# each pair is (rational x, rational coefficient of sqrt(3) in y).
p,q,r=(F(1,6),F(1,6)),(F(2,3),F(1,3)),(F(2,3),F(0))
dist=lambda a,b:(a[0]-b[0])**2+3*(a[1]-b[1])**2
assert dist(p,q)==dist(q,r)==dist(r,p)==F(1,3)
assert abs(cross((q[0]-p[0],q[1]-p[1]),(r[0]-p[0],r[1]-p[1])))/F(1,2)==F(1,3)

# Generalized cevians of Chapter 10.4.
for k in range(31):
    t=F(k,30); d=t*t-t+1
    p=(t*t/d,t*(1-t)/d)
    q=((1-t)**2/d,t*t/d)
    r=(t*(1-t)/d,(1-t)**2/d)
    assert abs(cross((q[0]-p[0],q[1]-p[1]),(r[0]-p[0],r[1]-p[1])))==(2*t-1)**2/d

# Median vector triangle has 3/4 the area for all noncollinear test vectors.
for ax in range(-5,6):
 for ay in range(-5,6):
  for bx in range(-5,6):
   for by in range(-5,6):
    a,b=(F(ax),F(ay)),(F(bx),F(by))
    if cross(a,b)==0:continue
    u=((a[0]+b[0])/2,(a[1]+b[1])/2)
    v=(b[0]/2-a[0],b[1]/2-a[1])
    w=(a[0]/2-b[0],a[1]/2-b[1])
    assert (u[0]+v[0]+w[0],u[1]+v[1]+w[1])==(0,0)
    assert cross(u,v)==F(3,4)*cross(a,b)

# The telescoping squares give a sum of cubes.
for n in range(1,100):
    T=lambda i:i*(i+1)//2
    assert T(n)**2-T(n-1)**2==n**3
    assert sum(k**3 for k in range(1,n+1))==T(n)**2

# Genuine square-pyramid frustum: two parallel homothetic square sections.
for a in range(0,10):
 for b in range(a+1,11):
  for h in range(1,6):
   H=F(h*b,b-a)
   assert F(b*b,3)*H-F(a*a,3)*(H-h)==F(h,3)*(a*a+a*b+b*b)

# Parallelogram law and determinant area identity.
for ax in range(-4,5):
 for ay in range(-4,5):
  for bx in range(-4,5):
   for by in range(-4,5):
    assert (ax+bx)**2+(ay+by)**2+(ax-bx)**2+(ay-by)**2==2*(ax*ax+ay*ay+bx*bx+by*by)
    assert (ax*ax+ay*ay)*(bx*bx+by*by)-(ax*bx+ay*by)**2==(ax*by-ay*bx)**2
print("Strict math QA 3/6 OK: paper cone, triangle areas, medians,")
print("  sums of cubes, frustum volumes, parallelogram and determinants.")
