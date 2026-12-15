"""Exact checks of Hoeffding covariance and sharp derivative bounds."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

checks = 0
for xs in combinations_with_replacement(range(3), 4):
    p = [F(xs.count(i), 4) for i in range(3)]
    c = [p[0], p[0]+p[1]]
    K = [[min(a,b)-a*b for b in c] for a in c]
    var = sum(p[i]*i*i for i in range(3))-sum(p[i]*i for i in range(3))**2
    assert sum(sum(row) for row in K) == var
    checks += 1
    for f, g in product(product(range(-1, 3), repeat=2), repeat=2):
        fv = [0, f[0], sum(f)]
        gv = [0, g[0], sum(g)]
        cov = sum(p[i]*fv[i]*gv[i] for i in range(3))-sum(p[i]*fv[i] for i in range(3))*sum(p[i]*gv[i] for i in range(3))
        assert cov == sum(f[i]*g[j]*K[i][j] for i,j in product(range(2), repeat=2))
        assert abs(cov) <= max(map(abs,f))*max(map(abs,g))*var
        checks += 2
        if min(f)>=0 and min(g)>=0:
            assert min(f)*min(g)*var <= cov <= max(f)*max(g)*var
            checks += 1
        if min(f)>0 and min(g)>0 and var>0:
            assert cov>0
            checks += 1
    for m,n in product(range(-2,3), repeat=2):
        assert sum(m*n*k for row in K for k in row)==m*n*var
        checks += 1
print(f'Covariance: {checks} exact assertions passed')
