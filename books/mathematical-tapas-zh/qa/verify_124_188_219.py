#!/usr/bin/env python3
"""Exact dependency-free mathematical checks for Volume II Tapas 124, 188, 219.

A passing result verifies these mathematical identities only; it is not
a substitute for original-source coverage or full-book XeLaTeX QA.
"""
from fractions import Fraction as F
from math import cos, sin, radians, isclose


def cross(p, q):
    return p[0]*q[1]-p[1]*q[0]


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def shoelace(points):
    return abs(sum(cross(p, points[(i+1) % len(points)])
                   for i,p in enumerate(points)))/2


def bilinear(a,b,c,d,u,v):
    return tuple((1-u)*(1-v)*a[k]+u*(1-v)*b[k]+u*v*c[k]+
                 (1-u)*v*d[k] for k in (0,1))


def check_219():
    quads = [
        ((0,0),(5,0),(4,3),(1,4)),
        ((0,0),(8,1),(7,6),(-1,5)),
        ((0,0),(3,0),(3,3),(0,3)),
    ]
    verified=0
    for source in quads:
        a,b,c,d=[tuple(map(F,p)) for p in source]
        total=shoelace((a,b,c,d))
        assert total>0
        for n in (1,2,3,4):
            lo,hi=F(n,2*n+1),F(n+1,2*n+1)
            e=bilinear(a,b,c,d,lo,lo)
            f=bilinear(a,b,c,d,hi,lo)
            g=bilinear(a,b,c,d,hi,hi)
            h=bilinear(a,b,c,d,lo,hi)
            assert shoelace((e,f,g,h))==total/(2*n+1)**2
            if n==2:
                assert sub(g,e)==tuple((c[k]-a[k])/5 for k in (0,1))
                assert sub(h,f)==tuple((d[k]-b[k])/5 for k in (0,1))
            verified+=1
        # Source-author comment to Tapa 219 mistakenly calls the neighboring
        # bilinear-grid cells parallelograms. Check the *true* area-average
        # statement and the exact diagonal-sum defect, independently.
        h=F(1,5)
        def cell(u,v):
            return tuple(bilinear(a,b,c,d,uu,vv) for uu,vv in
                         ((u,v),(u+h,v),(u+h,v+h),(u,v+h)))
        middle=cell(F(2,5),F(2,5))
        west,east=cell(F(1,5),F(2,5)),cell(F(3,5),F(2,5))
        south,north=cell(F(2,5),F(1,5)),cell(F(2,5),F(3,5))
        assert shoelace(middle)==(shoelace(west)+shoelace(east))/2
        assert shoelace(middle)==(shoelace(south)+shoelace(north))/2
        for vertices in (middle,west,east,south,north):
            diagonal_defect=tuple(vertices[0][k]+vertices[2][k]-
                                  vertices[1][k]-vertices[3][k]
                                  for k in (0,1))
            expected=tuple(h*h*(a[k]-b[k]+c[k]-d[k]) for k in (0,1))
            assert diagonal_defect==expected
            if any(expected):  # A generic convex quadrilateral, not a parallelogram.
                assert diagonal_defect!=(0,0)
        # Original eq. (7) printed an undefined t and noncomplementary
        # outer weights. Check the corrected map from the Chinese erratum.
        for u,v in ((F(1,5),F(3,5)),(F(1,2),F(1,2)),
                    (F(4,5),F(1,5))):
            du=tuple(v*(a[k]-d[k])+(1-v)*(b[k]-c[k]) for k in (0,1))
            dv=tuple(u*(a[k]-b[k])+(1-u)*(d[k]-c[k]) for k in (0,1))
            tri=lambda p,q,r: shoelace((p,q,r))
            rhs=2*u*v*tri(a,d,b)+2*(1-u)*v*tri(d,c,a)+\
                2*u*(1-v)*tri(b,a,c)+2*(1-u)*(1-v)*tri(d,c,b)
            assert -cross(du,dv)==rhs
    print("Tapa 219:",verified,"exact center-area ratios and Jacobians passed")


def check_124():
    # Ellipse tangent at O, with rays theta and theta-pi/2.
    a,b=1.7,1.45
    def radius(deg):
        theta=radians(deg)
        return (2*cos(theta)/a)/(cos(theta)**2/a**2+sin(theta)**2/b**2)
    for theta in (15,34,48,67):
        pth,qth=radians(theta),radians(theta-90)
        rp,rq=radius(theta),radius(theta-90)
        p=(rp*cos(pth),rp*sin(pth))
        q=(rq*cos(qth),rq*sin(qth))
        assert isclose((p[0]-a)**2/a**2+p[1]**2/b**2,1,abs_tol=1e-11)
        assert isclose((q[0]-a)**2/a**2+q[1]**2/b**2,1,abs_tol=1e-11)
        assert isclose(p[0]*q[0]+p[1]*q[1],0,abs_tol=1e-11)
        assert (p[0]-q[0])**2+(p[1]-q[1])**2 <= (2*a)**2+1e-11
    print("Tapa 124: radial boundary, orthogonality and diameter bound passed")


def check_188():
    # f=x1*x2 and h=x1: all feasible points minimize,
    # but Hessian(f+lambda*h)=[[0,1],[1,0]], det=-1.
    assert 0*0-1*1 == -1
    for x,lam,positive in ((2,F(-1,2),True),(-2,F(-3,2),False)):
        assert x*x==4 and 2*(x-1)+lam*2*x==0
        diag=2+2*lam,2-2*lam
        assert (diag[0]>=0 and diag[1]>=0)==positive
    print("Tapa 188: counterexample and hyperbola multipliers passed")


if __name__=="__main__":
    check_124()
    check_188()
    check_219()
    print("All checks passed; whole-book PDF not tested.")
