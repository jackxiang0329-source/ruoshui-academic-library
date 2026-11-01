#!/usr/bin/env python3
"""QC6: rigorous (5.125) absolute-error propagation from Poisson remainder.

Independent high-precision checks for five real (x,y) pairs, including y<0.
The bound concerns the INFINITE n-series, not its additional numerical tail.
"""
from pathlib import Path
import mpmath as mp

mp.mp.dps = 70
q = mp.exp(-4 * mp.pi**2)  # a=1/2 in (5.121)
E = 2*q/(1-q**3)
assert E < mp.mpf("1.432e-17")

cases = (
    ("0.7", "0.9"),
    ("1", "1"),
    ("2", "3"),
    ("0.4", "-1.25"),
    ("-1.1", "2.4"),
)
for xx, yy in cases:
    x, y = mp.mpf(xx), mp.mpf(yy)
    series = mp.mpc(0)
    for n in range(1, 160):
        f = (2*x*(1-mp.cos(2*x*y)*mp.cosh(n*y))
             + n*mp.sin(2*x*y)*mp.sinh(n*y))
        g = (2*x*mp.sin(2*x*y)*mp.cosh(n*y)
             + n*mp.cos(2*x*y)*mp.sinh(n*y))
        series += mp.exp(-mp.mpf(n)**2/4)/(n*n+4*x*x)*(f+1j*g)
    approx = (
        mp.erf(x)
        + mp.exp(-x*x)/(2*mp.pi*x)*
          (1-mp.cos(2*x*y)+1j*mp.sin(2*x*y))
        + 2*mp.exp(-x*x)/mp.pi*series
    )
    actual_error = abs(mp.erf(x+1j*y)-approx)
    rigorous_bound = (
        2/mp.sqrt(mp.pi)*mp.exp(-x*x)*E*
        mp.quad(lambda u: mp.exp(u*u), [0, abs(y)])
    )
    elementary_bound = (
        2/mp.sqrt(mp.pi)*mp.exp(-x*x)*E*abs(y)*mp.exp(y*y)
    )
    # n>=160 series truncation is negligible (<1e-1000 for these pairs).
    assert actual_error < rigorous_bound < elementary_bound, (
        x, y, actual_error, rigorous_bound)
    print("case", xx, yy,
          "actual", mp.nstr(actual_error, 12),
          "upper", mp.nstr(rigorous_bound, 12))

root = Path(__file__).resolve().parents[1]
source = root/"chapters/ch05-05-complex-erf-laplace-intro.tex"
if source.is_file():
    doc = source.read_text(encoding="utf-8")
    for required in (
        r"\tag{5.125}", r"E_{1/2}",
        r"\frac{2e^{-4\pi^2}}{1-e^{-12\pi^2}}",
        r"\int_0^{|y|}e^{u^2}",
        "有限项计算还需",
    ):
        assert required in doc, required
print("PASS QC6: provable erf approximation error bound and five 70-digit cases")
