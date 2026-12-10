"""精确有理多项式回归；依赖 SymPy，不替代一般定理证明。"""
import sympy as sp
from itertools import combinations

z = sp.Symbol("z")
def P(x):
    return sp.Poly(x,z,domain=sp.QQ)

maps = checks = 0
for d in range(1,7):
    for j in range(d+1):
        for c in (-2,1,3):
            A, B = P(z**d+c*z+2), P(z**j-3)
            if A.is_zero or B.is_zero or A.gcd(B).degree()>0:
                continue
            D = max(A.degree(),B.degree())
            W = A.diff()*B-A*B.diff()
            if W.is_zero:
                continue
            if A.degree()>B.degree():
                val, ei = None, A.degree()-B.degree()
            elif A.degree()<B.degree():
                val, ei = sp.Rational(0), B.degree()-A.degree()
            else:
                val = A.LC()/B.LC()
                ei = D-(A-B.mul_ground(val)).degree()
            assert W.degree()+ei-1 == 2*D-2
            maps += 1
            for targets in combinations([None,sp.Rational(-1),sp.Rational(0),sp.Rational(1),sp.Rational(2)],3):
                F = P(1)
                for a in targets:
                    F *= B if a is None else A-B.mul_ground(a)
                distinct = F.degree()-F.gcd(F.diff()).degree()
                I = int(val in targets)
                R = W
                while True:
                    G = R.gcd(F)
                    if G.degree()==0:
                        break
                    R = R.exquo(G)
                delta = R.degree()+(ei-1)*(1-I)
                assert distinct+I-D == 2+delta
                assert distinct-D == 2+delta-I
                checks += 1
print(f"有理映射{maps}个，三点截断及分歧余项{checks}组通过")
