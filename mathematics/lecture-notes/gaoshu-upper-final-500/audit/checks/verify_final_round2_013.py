"""第十三批有限精确算术回归；一般性证明见原稿。"""
from fractions import Fraction as Q
from math import comb

cases=0
for n in range(1,36):
    for a,b in [(0,1),(1,7),(1,3),(1,2),(2,3),(5,7),(1,1)]:
        x=Q(a,b)
        w=[comb(n,k)*x**k*(1-x)**(n-k) for k in range(n+1)]
        d=[Q(k,n)-x for k in range(n+1)]
        E=sum(v*abs(t) for v,t in zip(w,d))
        assert sum(w)==1
        assert sum(v*t for v,t in zip(w,d))==0
        assert sum(v*t*t for v,t in zip(w,d))==x*(1-x)/n
        assert E**2<=x*(1-x)/n
        # The explicitly specified cusp is of Lipschitz constant one.
        cusp=[abs(t) for t in d]
        assert all(abs(cusp[k+1]-cusp[k])<=Q(1,n) for k in range(n))
        cases+=1
for n in range(1,181):
    w=[comb(n,k) for k in range(n+1)]
    S=lambda power:Q(sum(v*abs(2*k-n)**power for k,v in enumerate(w)),2**n)
    A,B,C,D=(S(i) for i in (1,2,3,4))
    assert B==n and D==n*(3*n-2)
    assert B**2<=A*C and C*C<=B*D
    E=A/(2*n)
    assert Q(1,4*(3*n-2))<=E*E<=Q(1,4*n)
    # Independent finite binomial telescoping formula at x = 1/2.
    assert E==Q(comb(2*(n//2),n//2),2*4**(n//2))
print(f'第十三批：{cases} 组权重与尖点有理数样本，180 组中心点锐阶及有限和交叉核验通过。')

