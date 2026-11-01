#!/usr/bin/env python3
"""Second-pass independent regression: chapter 10.4.6--10.5 contour estimates.

Only Python standard library is used. Analytic proof is in the TeX manuscript
and qc-ch10-contour-decay.md; numerical sampling is a secondary check.
"""
import cmath
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PI = math.pi
B = math.sqrt(PI / 2)
GAUSS_A = B * (1 + 1j)

def close(label, actual, expected, tol=3e-8):
    if abs(actual - expected) > tol:
        raise AssertionError(f"{label}: {actual} vs {expected}, tolerance {tol}")

def integrate(f, x0, x1, n=4000):
    """Complex Simpson integral along the straight segment x0 to x1."""
    assert n % 2 == 0
    direction = x1 - x0
    h = 1.0 / n
    total = f(x0) + f(x1)
    for k in range(1, n):
        total += (4 if k % 2 else 2) * f(x0 + direction * (k * h))
    return total * direction * h / 3

def gaussian_g(z):
    return cmath.exp(-z*z) / (1 + cmath.exp(-2 * GAUSS_A * z))

def pv_1046(eps):
    def primitive(x):
        return math.atan(x)/2 + math.log(abs((1 + x)/(1 - x)))/4
    # Sum from 0 to 1-eps and 1+eps to infinity.
    return PI/4 + primitive(1-eps) - primitive(1+eps)

def main():
    gtex = (ROOT/"chapters/ch10-gaussian-integral.tex").read_text()
    t8 = (ROOT/"chapters/ch10-indented-contours-part2.tex").read_text()
    t9 = (ROOT/"chapters/ch10-indented-contours-part3.tex").read_text()
    for ok, label in (
        (r"e^{-(z-a)^2}" in gtex, "Gaussian left-side rewriting"),
        (r"e^{-2br}" in gtex, "Gaussian left-side denominator estimate"),
        (r"\frac{2\pi e^{-aS}}" in t8, "10.4.8 left side rate"),
        (r"\frac{\pi}{e^S-e^{-S}}" in t9, "10.4.9 left side rate"),
    ):
        if not ok: raise AssertionError("Missing written proof: " + label)

    # Right-hand side and left-hand side both decay, but the denominator
    # must be rewritten on the left. The integral is numerically evaluated
    # INDEPENDENTLY from the analytic bound.
    for radius in (2.0, 3.0, 4.0):
        bound = 2 * abs(GAUSS_A) * math.exp(-radius**2 + B**2)
        for side in ("left", "right"):
            start = radius if side == "right" else -radius
            actual = abs(integrate(gaussian_g, start, start + GAUSS_A))
            if actual > bound * (1 + 1e-6):
                raise AssertionError(f"10.5 {side} r={radius}: {actual} > {bound}")

    # 10.4.8: f=e^(alpha z)/(e^z+1), horizontal height 2*pi.
    for alpha in (.3, .7):
        def f(z):
            return cmath.exp(alpha*z)/(cmath.exp(z) + 1)
        for radius in (2., 4.):
            left = abs(integrate(f, -radius+2j*PI, -radius))
            left_bound = 2*PI*math.exp(-alpha*radius)/(1-math.exp(-radius))
            right = abs(integrate(f, radius, radius+2j*PI))
            right_bound = 2*PI*math.exp(alpha*radius)/(math.exp(radius)-1)
            if left > left_bound*(1+1e-6) or right > right_bound*(1+1e-6):
                raise AssertionError("10.4.8 vertical-side estimate")

            # 10.4.9: h=e^(i alpha z)/(e^z-e^-z), height pi.
            def h(z):
                return cmath.exp(1j*alpha*z)/(cmath.exp(z)-cmath.exp(-z))
            l = abs(integrate(h,-radius+1j*PI,-radius))
            ceiling = PI/(math.exp(radius)-math.exp(-radius))
            if l > ceiling*(1+1e-6):
                raise AssertionError("10.4.9 left vertical-side estimate")

    # Source examples: 10.4.6 CPV and 10.4.10 sector integral.
    for eps in (1e-3,1e-4,1e-5):
        close(f"10.4.6 PV epsilon {eps}",pv_1046(eps),PI/4,tol=2*eps)
    def integrand(t):
        if t==1: return 0.
        x=t/(1-t)
        return x/(1+x**6)/(1-t)**2
    numerical = integrate(integrand,0.0,1.0,n=8000).real
    close("10.4.10 sector result",numerical,PI*math.sqrt(3)/9,tol=1e-8)

    print("PASS Chapter 10.4.6-10.5: 3 Gaussian paired slants, 8 rectangle sides,")
    print("4 indented-rectangle left sides, CPV and sector value")
    print("Not a proof of source translation fidelity or whole-book PDF rendering.")

if __name__ == "__main__":
    main()
