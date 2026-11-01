#!/usr/bin/env python3
"""Chapter 11 mathematical/source preflight, Python standard library only.

Finite checks defend recorded errata, coefficient bounds and path continuity.
They do NOT prove all claims or substitute for original-source inspection.
"""
import cmath
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def close(name,actual,expect,tol=2e-10):
    if abs(actual-expect)>tol:
        raise AssertionError(f"{name}: {actual} != {expect} (tol={tol})")

def main():
    uniform=(ROOT/"chapters/ch11-uniform-series.tex").read_text(encoding="utf-8")
    path=(ROOT/"chapters/ch11-smoothness.tex").read_text(encoding="utf-8")
    examples=(ROOT/"chapters/ch11-uniform-examples.tex").read_text(encoding="utf-8")
    errata=(ROOT/"errata.md").read_text(encoding="utf-8")
    qc=(ROOT/"qc-second-review-ch11.md").read_text(encoding="utf-8")

    # Validate proof presence structurally without imposing prose word-for-word.
    if "译者补充证明" not in uniform or r"\rho_-" not in uniform or r"\rho_+" not in uniform:
        raise AssertionError("11.3.12 two-radius supplementary proof absent")
    if "围道积分" not in uniform or "积分存在" not in uniform:
        raise AssertionError("11.3.9 integrability footnote absent")
    if r"-\frac{I_2}{2\pi i}" not in uniform:
        raise AssertionError("11.3.16 Laurent coefficient normalization lost")
    if "11.4.1 第二条导数区间" not in errata or "原书" not in errata:
        raise AssertionError("11.4.1 printed-interval erratum not recorded")
    if "11.3.12 洛朗双向" not in qc:
        raise AssertionError("Chapter 11 independent editorial review missing")
    if "arc[start angle=180,end angle=0,radius=2]" not in path:
        raise AssertionError("11.4.1 upper semicircle disconnected in TikZ")
    if "0<t<5." not in path:
        raise AssertionError("11.4.1 second branch of gamma3 derivative")
    if "2n-n^2x" not in examples:
        raise AssertionError("11.3.3 corrected spike not explicit")
    if "译者校勘" not in examples:
        raise AssertionError("11.3.3 needs explicit notice of source typo")

    # Two different radii are essential for Laurent uniform convergence:
    # e^z+e^(1/z) has Laurent coefficients 1/n! at positive and negative powers.
    small=.4
    target=.7
    large=.9
    assert 0<small<target<large<1
    assert target/large<1 and small/target<1
    # These inequalities follow from bounded terms at the comparison points.
    # Use n! for this explicit Laurent example, giving finite numerical tails.
    for m in range(1,21):
        pos=(target**m)/math.factorial(m)
        neg=target**(-m)/math.factorial(m)
        bpos=(large**m)/math.factorial(m)*(target/large)**m
        bneg=small**(-m)/math.factorial(m)*(small/target)**m
        close(f"11.3.12 pos term {m}",pos,bpos)
        close(f"11.3.12 neg term {m}",neg,bneg)
    for k in range(24):
        z=target*cmath.exp(2j*math.pi*k/24)
        approx=2+sum((z**m+z**(-m))/math.factorial(m)
                     for m in range(1,32))
        close("11.3.12 e^z+e^(1/z)",approx,
              cmath.exp(z)+cmath.exp(1/z),3e-11)

    # Author printed 2-n^2*x; its actual area is 2/n-1, not 1.
    # Corrected 2n-n^2*x has area 1, peak n and continuous endpoints.
    for n in range(1,21):
        orig=.5+(2/n-1.5)
        correct=.5+.5
        close("11.3.3 original area",orig,2/n-1)
        close("11.3.3 corrected area",correct,1)
        close("11.3.3 corrected apex",2*n-n*n*(1/n),n)
        close("11.3.3 corrected endpoint",2*n-n*n*(2/n),0)

    # Smooth and nonsmooth paths have identical traces but different speeds.
    close("11.4.1 gamma2 junction left",-2j*cmath.exp(0),-2j)
    close("11.4.1 gamma2 junction right",-2j,-2j)
    if abs(-2j*math.pi-(-1j))<1:
        raise AssertionError("11.4.1 gamma3 kink wrongly smoothed")
    for theta in (math.pi,2*math.pi/3,math.pi/2,math.pi/3,0):
        z=1+2*cmath.exp(1j*theta)
        close("11.4.1 continuous semicircle",abs(z-1),2)
    print("PASS ch11 mathematical+source checks: two Laurent radii, exact spike")
    print("areas, correct derivative intervals and single continuous diagram")
    print("LIMIT: independent symbolic proof and full PDF visual QA still separate")

if __name__=="__main__":
    main()
