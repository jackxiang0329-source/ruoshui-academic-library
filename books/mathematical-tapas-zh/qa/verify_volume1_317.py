#!/usr/bin/env python3
"""Tapa317 global Jorgens proof: exact rational Lewy/Cayley regression.

This tests algebraic identities, NOT the analytic Liouville theorem itself.
"""
import argparse
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))

def inv(A):
    a,b=A[0];c,d=A[1]
    det=a*d-b*c
    assert det!=0
    return ((d/det,-b/det),(-c/det,a/det))

def check_math():
    I=((Q(1),Q(0)),(Q(0),Q(1)))
    tested=0
    for scale,tilt in product((Q(1,2),Q(1),Q(3,2),Q(2),Q(4)),
                              (Q(-2),Q(-1,3),Q(0),Q(1,2),Q(3))):
        # H=L L^T is symmetric SPD and det H = 1.
        L=((scale,tilt),(Q(0),1/scale))
        LT=((L[0][0],L[1][0]),(L[0][1],L[1][1]))
        H=mm(L,LT)
        assert H[0][1]==H[1][0]
        assert H[0][0]>0 and H[0][0]*H[1][1]-H[0][1]**2==1
        plus=tuple(tuple(H[i][j]+I[i][j] for j in range(2)) for i in range(2))
        minus=tuple(tuple(H[i][j]-I[i][j] for j in range(2)) for i in range(2))
        T=mm(minus,inv(plus))
        assert T[0][1]==T[1][0] and T[0][0]+T[1][1]==0
        a,b=T[0][0],T[0][1]
        assert a*a+b*b<1
        ip=tuple(tuple(I[i][j]+T[i][j] for j in range(2)) for i in range(2))
        im=tuple(tuple(I[i][j]-T[i][j] for j in range(2)) for i in range(2))
        assert mm(ip,inv(im))==H
        # For quadratic f, y=(I+H)x+ell, w=(H-I)x+ell.
        for x in ((Q(0),Q(0)),(Q(1,2),Q(-2)),(Q(3),Q(5,7))):
            ell=(Q(2,3),Q(-5,4))
            y=tuple(sum(plus[i][k]*x[k] for k in range(2))+ell[i] for i in range(2))
            recovered=tuple(sum(inv(plus)[i][k]*(y[k]-ell[k])
                                for k in range(2)) for i in range(2))
            assert recovered==x
            w=tuple(sum(minus[i][k]*x[k] for k in range(2))+ell[i] for i in range(2))
            Tw=tuple(sum(T[i][k]*y[k] for k in range(2)) for i in range(2))
            at_origin=tuple(ell[i]-sum(T[i][k]*ell[k] for k in range(2))
                            for i in range(2))
            assert tuple(w[i]-Tw[i] for i in range(2))==at_origin
        tested+=1
    # A strictly convex but nonquadratic solution on a proper open set:
    # g(s,t)=s³/6+t²/(2s), s>0. This directly tests the need for R².
    local_count=0
    for s,t in product((Q(1,3),Q(1),Q(3,2),Q(2),Q(7)),
                       (Q(-2),Q(0),Q(1,4),Q(5))):
        h11=s+t*t/s**3
        h12=-t/s**2
        h22=1/s
        assert h22>0 and h11*h22-h12*h12==1
        local_count+=1
    assert local_count==20
    print("PASS 317: 20 exact half-plane nonquadratic convex Hessian cases")
    print("PASS 317: 25 rational SPD determinant-one Hessians, Lewy/Cayley algebra")

def check_source(root):
    path=root/"chapters/volume1-problems-315-333.tex"
    source=path.read_text(encoding="utf8")
    a=source.index(r"\tapaproblem{317")
    b=source.index(r"\tapaproblem{318",a)
    part=source[a:b]
    for anchor in (
        "全局 Lewy 变量变换法",
        r"\Phi(x)=x+\nabla f(x)",
        "全局 $C^1$ 微分同胚",
        r"D_yw=(H-I_2)(H+I_2)^{-1}",
        "Cauchy--Riemann 方程",
        "|F'",
        "Liouville 定理",
        r"\det Q=1",
        r"g(s,t)=\frac{s^3}{6}+\frac{t^2}{2s}",
    ):
        assert anchor in part,anchor
    print("PASS 317: original C2 theorem and complete complex-analytic proof present")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--math-only",action="store_true")
    ap.add_argument("--root",type=Path,default=ROOT)
    args=ap.parse_args()
    check_math()
    if not args.math_only:check_source(args.root)
    print("Algebra/source regression only; no full PDF acceptance.")
