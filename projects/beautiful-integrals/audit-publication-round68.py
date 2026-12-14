"""Exact polynomial and discrete checks of CRPS score and variance."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def integral_square(coeff, a, b):
    return sum(c*d*(b**(i+j+1)-a**(i+j+1))/(i+j+1)
               for i,c in enumerate(coeff) for j,d in enumerate(coeff))


uniform = 0
for n in range(1, 51):
    for j in range(n+1):
        y = F(j,n)
        theta = (y**3+(1-y)**3)/3
        # Conditional kernel mean, obtained by integrating min distances.
        left = [y*y/2-theta, F(0), -F(1,2)]
        right = [-y+y*y/2-theta, F(1), -F(1,2)]
        vg = integral_square(left,F(0),y)+integral_square(right,y,F(1))
        assert vg == F(1,45)-y*y*(1-y)**2/3
        assert F(1,720)<=vg<=F(1,45)
        uniform += 2
vr = F(2,3)*(F(1,4)-F(2,5)+F(1,6))
assert vr == F(1,90)
uniform += 1

score = 0
samples = list(combinations_with_replacement(range(4),4))
for xs, ys in product(samples,repeat=2):
    f = [F(sum(x<=t for x in xs),4) for t in range(3)]
    g = [F(sum(y<=t for y in ys),4) for t in range(3)]
    def risk(c):
        return sum(sum((v-int(y<=t))**2 for t,v in enumerate(c)) for y in ys)/4
    gap = risk(f)-risk(g)
    energy = F(2*sum(abs(x-y) for x,y in product(xs,ys))-sum(abs(x-z) for x,z in product(xs,xs))-sum(abs(y-z) for y,z in product(ys,ys)),16)
    assert gap == sum((a-b)**2 for a,b in zip(f,g))
    assert gap == energy/2
    assert (gap==0) == (xs==ys)
    score += 3
print(f'Uniform: {uniform}; score: {score}; total: {uniform+score}')
