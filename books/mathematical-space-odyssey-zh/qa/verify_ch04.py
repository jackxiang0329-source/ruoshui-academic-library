#!/usr/bin/env python3
"""独立数学核验：第四章《剖分》。不代替几何插图逐图比对。"""
from __future__ import annotations
from math import sqrt, isclose
from random import Random

def eq(x, y):
    return isclose(x, y, rel_tol=2e-11, abs_tol=1e-10)

def verify_math():
    phi = (1+sqrt(5))/2
    rng = Random(404)
    for _ in range(3000):
        s = rng.uniform(.15, 25)
        t = s/sqrt(2)
        vt=s**3*sqrt(2)/12
        vo=s**3*sqrt(2)/3
        assert eq(vt, t**3-4*(s**3*sqrt(2)/24))
        assert eq(vo, (2*s)**3*sqrt(2)/12-4*vt)
        assert eq(vo,4*vt)
        assert eq(vo/2,s**3*sqrt(2)/6)
        assert eq(vo+8*vt,s**3*sqrt(2))
        vd=s**3*(7*phi+4)/2
        assert eq(vd,s**3*(15+7*sqrt(5))/4)
        assert eq(vd,s**3*(2*phi+1)+6*(s**3*phi/4+s**3/6))
        d=2*s*sqrt(3)/3
        assert eq(2*d**3, 16*s**3*sqrt(3)/9)
        a,b=sorted([rng.uniform(.3,8),rng.uniform(.3,8)])
        h=rng.uniform(.2,7)
        x=a*h/(b-a) if b>a else None
        if x is not None:
            v=h*(a*a+a*b+b*b)/3
            assert eq(v,(b*b*(x+h)-a*a*x)/3)
            assert h*a*b<=v+1e-9<=h*(a*a+b*b)/2+1e-9
        bx,by,bz=[rng.uniform(.1,15) for _ in range(3)]
        aa=sqrt(bx*bx+by*by)
        bb=sqrt(bx*bx+bz*bz)
        cc=sqrt(by*by+bz*bz)
        xyz=sqrt((aa*aa+bb*bb-cc*cc)/2)*sqrt((aa*aa+cc*cc-bb*bb)/2)*sqrt((bb*bb+cc*cc-aa*aa)/2)
        volume=sqrt(((aa*aa+bb*bb-cc*cc)*(aa*aa+cc*cc-bb*bb)*(bb*bb+cc*cc-aa*aa))/72)
        assert eq(volume,xyz/3)
    admissible={
      15:(4,[(7,2),(8,1)]),20:(3,[(1,2),(19,1)]),
      22:(4,[(6,2),(16,1)]),48:(6,[(24,2),(24,1)]),
      49:(6,[(4,3),(9,2),(36,1)]),
      50:(4,[(2,2),(48,1)]),
      51:(6,[(5,3),(5,2),(41,1)]),
      52:(8,[(1,6),(35,2),(16,1)]),
      53:(9,[(26,3),(27,1)]),
      54:(8,[(6,4),(2,3),(4,2),(42,1)]),
    }
    for pieces,(side,parts) in admissible.items():
        assert sum(k for k,_ in parts)==pieces
        assert sum(k*unit**3 for k,unit in parts)==side**3
    assert 3**3+4**3+5**3+3*16**3+40*8**3+33**3==41**3
    assert sum([1,1,1,3,40,1])==47
    print("Chapter 4 formulas and listed cubic decompositions: OK")

if __name__=="__main__":
    verify_math()
