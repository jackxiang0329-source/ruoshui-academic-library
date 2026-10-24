#!/usr/bin/env python3
"""Source-specific regressions for Tapa 14, 26, 31, from orig PDF pp. 11-17/111.

These checks protect the corrected wording and test finite mathematical examples.
They do not establish a whole-book mathematical proof or successful XeLaTeX PDF.
"""
from pathlib import Path
from fractions import Fraction as Q
import math

root = Path(__file__).resolve().parents[1]
problem = (root/"chapters/volume1-problems-001-037.tex").read_text(encoding="utf-8")
hints = (root/"chapters/volume1-original-hints-001-037.tex").read_text(encoding="utf-8")

def section(source, k, marker):
    start = source.index(marker + "{" + str(k))
    nxt = source.find(marker + "{", start+len(marker)+2)
    return source[start:] if nxt<0 else source[start:nxt]

# #14: the original's "m/h" refers to miles per hour, not metres per hour.
h14 = section(hints,14,r"\tapasoriginalhint")
assert "每小时 $30$ 英里" in h14 and "米" in h14  # only in translator warning
assert "不可误译" in h14
# The harmonic mean of the two speeds never attains 20 mph for finite v>0.
for v in (Q(1,2), Q(10), Q(30), Q(100), Q(10**5)):
    speed = 2/(Q(1,10)+1/v)
    assert speed < 20

# #26 original F(x)=int(f)-x/2 has F'=f-1/2:
# its stationary point need not itself solve the sought f(x)=x.
h26=section(hints,26,r"\tapasoriginalhint")
assert r"F(x)=\int_0^x f(t)" in h26 and r"G(x)=\int_0^x" in h26
assert "f(c)=c" in h26 and "译者补证" in h26
# Test exact family f(x)=1/2+a(x-1/2), all with integral 1/2.
for a in (Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(5)):
    def f(x):
        return Q(1,2)+a*(x-Q(1,2))
    assert f(Q(1,2))==Q(1,2)
    # Their G' vanishes at c=1/2 by the correct auxiliary function.
    assert f(Q(1,2))-Q(1,2)==0
# Explicit logical gap: original F'(x)=0 for all x if f is 1/2,
# but x=1/3 does not solve f(x)=x.
assert Q(1,2)-Q(1,2)==0 and Q(1,2)!=Q(1,3)

# #31 restore the printed RHS upper bound pi/2 instead of a silently
# equivalent integral over [0,pi], as the historical text actually has.
p31=section(problem,31,r"\tapaproblem")
assert r"\int_0^{\pi/2}f(\sin x)" in p31
assert r"\frac\pi2\int_0^\pi" in p31 # explicitly marked as equivalent
h31=section(hints,31,r"\tapasoriginalhint")
assert r"\int_0^{\pi/2}x f(\sin x)" in h31
assert r"\int_0^\pi x f(\sin x)" in h31
# Independently evaluate both sides of the PRINTED interval formula
# using composite Simpson quadrature; avoid tautological constant==constant.
def simpson(fn,a,b,n=2048):
    assert n>0 and n%2==0
    h=(b-a)/n
    return h/3*(fn(a)+fn(b)+
                4*sum(fn(a+i*h) for i in range(1,n,2))+
                2*sum(fn(a+i*h) for i in range(2,n,2)))

pi=math.pi
for fn in (lambda t:1.0, lambda t:t, lambda t:t*t):
    lhs=simpson(lambda x:x*fn(math.sin(x)),0,pi)
    printed=pi*simpson(lambda x:fn(math.sin(x)),0,pi/2)
    equivalent=(pi/2)*simpson(lambda x:fn(math.sin(x)),0,pi)
    assert abs(lhs-printed)<5e-11,(lhs,printed)
    assert abs(lhs-equivalent)<5e-11,(lhs,equivalent)
print("PASS: vol1 source pp111 Hints 14/26/31 bilingual unit and range guards")
print("PASS: finite exact Rolle witnesses; separately integrated f=1,t,t^2")
print("Only these finite regression witnesses were executed.")
