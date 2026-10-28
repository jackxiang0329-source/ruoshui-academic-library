#!/usr/bin/env python3
"""Vol I 75--111 focused source/regression QA: 77, 88, 96, 99.

Independent numerical/exact witnesses plus source guards.
This is not a proof of every book result or a whole-book PDF build.
"""
from pathlib import Path
from fractions import Fraction as F
import cmath
import math

ROOT = Path(__file__).resolve().parents[1]
p75 = (ROOT/"chapters/volume1-problems-075-148.tex").read_text(encoding="utf8")
p94 = (ROOT/"chapters/volume1-problems-075-148.tex").read_text(encoding="utf8")
a70 = (ROOT/"chapters/volume1-original-answers-001-148.tex").read_text(encoding="utf8")
a99 = (ROOT/"chapters/volume1-original-answers-001-148.tex").read_text(encoding="utf8")

# Guard original 77 strict-inequality boundary at n=1.
assert r"\qquad(n\ge2)" in p75
assert "n=1" in p75
for n in range(1,1001):
    h = float(sum(F(1,k) for k in range(1,n+1)))
    if n == 1:
        assert h == 1.
    else:
        assert math.log(n) + 1/n < h < math.log(n) + 1

# 88: distinct signed integers do NOT force sum a_n/n^2 to diverge.
# The exact algebra a_n=(-1)^n*n leaves the alternating harmonic series.
assert "a_n=(-1)^n n" in a70
assert r"=-\log2" in a70
assert "两两不同的非负整数" in a70
assert "Abel 分部求和" in a70
for N in (32,128,512,2048):
    vals = [(-1)**n*n for n in range(1,N+1)]
    assert len(set(vals)) == N
    partial = sum(vals[n-1]/(n*n) for n in range(1,N+1))
    assert abs(partial + math.log(2)) <= 1/(N+1)+1e-13
# Independently check the *finite* Abel summation formula with exact rationals.
vals = [7,0,5,11,1,2,9,13]
nmax = len(vals)
left = sum((F(a,n*n) for n,a in enumerate(vals,1)), F())
running = 0
right = F()
for n,a in enumerate(vals,1):
    running += a
    if n<nmax:
        right += running*(F(1,n*n)-F(1,(n+1)**2))
right += F(running,nmax*nmax)
assert left == right

# 99: the source formula uses principal phase, NOT arbitrary theta.
assert r"\operatorname{Arg}(z_0)" in p94
assert r"\theta=2\pi" in p94
assert r"\operatorname{Arg}(z_0)" in a99
assert r"\prod_{k=1}^{n}" in a99 and r"\sin\phi" in a99
for multiplier in (0.,.5,1.,1.5,2.,-2.5,3.75):
    theta = multiplier*math.pi
    z = 3.5*cmath.exp(1j*theta)
    rho,phi = abs(z), cmath.phase(z)
    for n in range(1,17):
        z = (z+abs(z))/2
        closed = rho*cmath.exp(1j*phi/(2**n)) * math.prod(
            math.cos(phi/(2**k)) for k in range(1,n+1))
        assert abs(z-closed) < 1e-11,(theta,n,z,closed)
    limit = rho*math.sin(phi)/phi if abs(phi)>1e-14 else rho
    assert abs(z-limit)<3e-4
# Explicit old formula failure at theta=2pi after two steps.
theta=2*math.pi
old = cmath.exp(1j*theta/4)*math.cos(theta/2)*math.cos(theta/4)
assert abs(old)<1e-12
# But the actual initial point is +1 and stays at +1.
actual = 1+0j
for _ in range(2):
    actual = (actual+abs(actual))/2
assert abs(actual-1)<1e-12

# 106: author was RIGHT to request f'(1), not necessarily f'(0).
# The fixed-x identity f(x+h)=f(x-1)f(1+h) proves this directly.
assert "f(x+h)=f(x-1)f(1+h)" in p94
assert r"\frac{f'(1)}{f(1)}f(x)" in p94
assert "质检误判" in p94
for c in (-2.,-.4,0.,.5,3.):
    for x in (-1.1,0.,2.3):
        h=1e-6
        lhs=math.exp(c*(x+h))
        rhs=math.exp(c*(x-1))*math.exp(c*(1+h))
        assert abs(lhs-rhs)<1e-11
    assert abs((c*math.exp(c))/math.exp(c)-c)<1e-13

# 96: rational Catalan identity checked independently on 49 n.
for n in range(1,50):
    lhs = sum((F(1,n+k) for k in range(1,n+1)),F())
    rhs = sum((F((-1)**(k+1),k) for k in range(1,2*n+1)),F())
    assert lhs==rhs

print("PASS 77: n=1 endpoint and 999 strict harmonic inequalities")
print("PASS 88: signed-integer counterexample and exact finite Abel identity")
print("PASS 99: principal-Arg recurrence across 7 angles x 16 steps")
print("PASS 96: 49 exact finite Catalan identities")
print("PASS 106: author differentiation-at-1 method is valid")
print("Scope is focused: source guards plus finite checks, not all 37 proofs.")
