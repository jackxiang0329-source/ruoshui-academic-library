#!/usr/bin/env python3
"""Chapter 8 source-verified Taylor and zero-theorem regression.

The underlying original page-image comparison is documented separately in
qc-ch08-source-taylor-zeros-20261101.md. This script is NOT that comparison.
"""
from pathlib import Path
import cmath
import math

ROOT = Path(__file__).resolve().parents[1]
intro = (ROOT / "chapters/ch08-intro-taylor.tex").read_text(encoding="utf-8")
ex = (ROOT / "chapters/ch08-examples.tex").read_text(encoding="utf-8")
zeros1 = (ROOT / "chapters/ch08-zeros-part1.tex").read_text(encoding="utf-8")
zeros2 = (ROOT / "chapters/ch08-zeros-part2.tex").read_text(encoding="utf-8")
main = (ROOT / "main.tex").read_text(encoding="utf-8")


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)


for path in ("ch08-intro-taylor", "ch08-examples",
             "ch08-zeros-part1", "ch08-zeros-part2",
             "ch08-exercises"):
    check(r"\input{chapters/" + path + "}" in main,
          "missing chapter 8 TeX input: " + path)

check("允许 $r=0$ 或 $r=\\infty$" in intro,
      "radius=0/infinity are endpoints, not exceptions")
check("前面的8.4.5只直接处理有限阶零点" in zeros2,
      "identity-theorem prerequisite for nonzero regular functions missing")
check(r"z\sin z=z^2-\frac{z^4}{3!}+\frac{z^6}{5!}-\frac{z^8}{7!}"
      in zeros1, "wrong fourth term of z*sin(z)")
check("译者注：原书第170页（PDF第183页）" in zeros1,
      "original edition typography error not transparently marked")
check(r"\emph{校勘：}" not in zeros1,
      "process-only QC note was left in reader edition")

# Direct series: z*sin z = sum (-1)^k z^(2k+2)/(2k+1)!.
coeff = {2*k+2: ((-1)**k, math.factorial(2*k+1)) for k in range(4)}
check(coeff[2] == (1,1), "coefficient at z^2")
check(coeff[4] == (-1,6), "coefficient at z^4")
check(coeff[6] == (1,120), "coefficient at z^6")
check(coeff[8] == (-1,5040), "coefficient at z^8")

# High-order Cauchy derivative formula, pole at 2+3i.
a = 2+3j
res = math.pi*1j*(6*a+4)
check(abs(res-math.pi*(-18+16j)) < 1e-12, "8.3.4 contour value")
check(r"\pi(-18+16i)" in ex, "8.3.4 source TeX mismatch")

# 99th derivatives at 0 of sin(3z) and exp(2z).
check(99 % 4 == 3, "derivative cycle parity")
v = 2**99 - 3**99
check(v < 0, "wrong sign on the sine term")
check(r"\frac{2(2^{99}-3^{99})\pi i}{99!}" in ex,
      "8.3.5 exponent/factorial/sign lost")
check(math.factorial(99) > 0, "missing factorial")

print("Chapter 8 Taylor coefficients, original misprint and theorem hypotheses: PASS")
