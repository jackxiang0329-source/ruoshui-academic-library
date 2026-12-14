"""Exact finite checks of stop-loss equality and fourth-power rounding."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

samples = list(combinations_with_replacement(range(5), 4))
stoploss = 0
for xs, ys in product(samples, repeat=2):
    d = [F(sum(x<=j for x in xs)-sum(y<=j for y in ys),4) for j in range(4)]
    D = [F(sum(max(x-j,0) for x in xs)-sum(max(y-j,0) for y in ys),16) for j in range(5)]
    W1 = sum(abs(v) for v in d)/4
    E = sum(v*v for v in d)/4
    osc = max(D)-min(D)
    assert W1*W1 <= E <= osc
    assert (W1*W1 == E) == (len(set(map(abs,d))) == 1)
    assert (E == osc) == (all(D[x]==min(D) for x in xs) and all(D[y]==max(D) for y in ys))
    stoploss += 3
    if sum(xs)==sum(ys) and (min(D)>=0 or max(D)<=0):
        assert W1*W1 <= E <= max(map(abs,D))
        stoploss += 1
rounding = 0
for h in (F(1),F(1,2),F(2,5),F(1,7)):
    for n in range(1,81):
        for j in range(n+1):
            v = F(j,n); z=v*(1-v)
            cost = (1-v)*(h*v)**4+v*(h*(1-v))**4
            assert cost == h**4*z*(1-3*z)
            assert h**4/12-cost == 3*h**4*(z-F(1,6))**2
            rounding += 2
print(f'Stop-loss: {stoploss}; rounding: {rounding}; total: {stoploss+rounding}')
