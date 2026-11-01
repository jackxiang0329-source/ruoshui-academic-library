#!/usr/bin/env python3
"""QC6: Exercise 3.11(a) exact cot*coth residue sum; (b,c) convergence.

Numerical evidence supplements the rigorous contour and Diophantine proofs
included in ch03-problems.tex. The b,c results are only convergence, not sums.
"""
from pathlib import Path
import mpmath as mp

mp.mp.dps = 90
P = mp.pi
exact = 7*P**3/180
# Independent Lambert-series representation from coth(pi n):
# coth(t) = 1 + 2/(e^{2t}-1).
lambert = mp.zeta(3) + 2*mp.fsum(
    1/(n**3*mp.expm1(2*P*n)) for n in range(1, 61)
)
assert abs(exact-lambert) < mp.mpf("1e-80"), (exact, lambert)
# The Laurent coefficient of cot(z)coth(z) supplies -7/45.
# Check the coefficient by high precision at several tiny arguments.
for z in (mp.mpf("1e-10"), mp.mpf("1e-13"), mp.mpf("1e-16")):
    product = (z*mp.cot(z))*(z*mp.coth(z))
    coeff = (product-1)/z**4
    assert abs(coeff+mp.mpf(7)/45) < mp.mpf("1e-15"), coeff

# Pell-type integer obstruction: |2n^2 - m^2| >= 1.
# It yields ||sqrt(2)n|| >= 1/((2sqrt(2)+1/2)n).
for n in range(1, 5001):
    t = mp.sqrt(2)*n
    nearest = int(mp.floor(t+mp.mpf("0.5")))
    assert nearest*nearest != 2*n*n
    assert abs(t-nearest) >= 1/((2*mp.sqrt(2)+mp.mpf("0.5"))*n)
    theta = P*t
    assert abs(mp.sin(theta)) >= 2*abs(t-nearest) - mp.mpf("1e-70")
    assert abs(1/(n**5*mp.sin(theta))) < 2/n**4
    assert abs(mp.cot(theta)/n**3) < 2/n**2

root = Path(__file__).resolve().parents[1]
path = root/"chapters/ch03-problems.tex"
if path.is_file():
    s = path.read_text(encoding="utf-8")
    start = s.index(r"\textbf{习题 3.11(a) 完整留数解答")
    end = s.index(r"\medskip\noindent\textbf{3.12}", start)
    proof = s[start:end]
    for required in (
        r"\cot(\pi z)\coth(\pi z)",
        r"\frac{7\pi^4}{45}",
        r"\frac{7\pi^3}{180}",
        r"\oint_{\Gamma_N}",
        "绝对收敛",
        "收敛性证明",
        "非原书内容",
    ):
        assert required in proof, required
print("PASS QC6: Exercise 3.11(a) exact 90-digit sum and 3.11(b,c) convergence")
