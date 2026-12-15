"""Finite regression checks for ERH teaching translation round 15, not a proof."""
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import re, sys, math
import sympy as S

def clock_checks():
    n = 0
    for q, s, ell, ds, ratio in product((1000,1009,2003),(Q(4,5),Q(1),Q(6,5)),(Q(4,5),Q(1),Q(6,5)),(Q(0),Q(1,100),Q(1,10),Q(1,5)),(Q(0),Q(1,2),Q(1))):
        dl=-ds*ratio/q**2
        if not Q(4,5)<=s+ds<=Q(6,5) or not Q(4,5)<=ell+dl<=Q(6,5): continue
        lhs=(s+ds)/(ell+dl)-s/ell
        rhs=ds/(ell+dl)-s*dl/((ell+dl)*ell)
        assert lhs==rhs and ds/2<=lhs<=2*ds
        n+=1
    return n

def matrix_checks():
    n=0
    for x,y,u,v in product(range(-2,3),repeat=4):
        D=S.Matrix([Q(x),1-Q(x)]); sigma=S.Matrix([[1,1]])
        T=lambda a:a*D*sigma
        assert sigma*D==S.eye(1) and T(u)*T(v)==T(u*v)
        assert T(y+u)==T(y)+T(u)
        assert T(1)!=S.eye(2)
        n+=1
    for p in (2,3,5,7):
        # commuting truncated multiplication operators; bit not idempotent
        J=S.zeros(5)
        for i in range(4): J[i+1,i]=1
        for a,b in product(range(p),repeat=2):
            assert (a*J*b*J-b*J*a*J).applyfunc(lambda x:x%p)==S.zeros(5)
        assert J**2!=J and J**5==S.zeros(5)
    return n

def orthogonality():
    # Reduce the finite character sum modulo the cyclotomic polynomial: exact.
    z=S.Symbol('z'); n=0
    for d in range(1,13):
        poly=S.Poly(S.cyclotomic_poly(d,z),z)
        for a,g,j in product(range(d),range(d),range(1,5)):
            r=(a*j-g)%d
            f=S.Poly(sum(z**((r*k)%d) for k in range(d)),z)
            assert f.rem(poly).as_expr()==(d if r==0 else 0)
            n+=1
    return n

def lift_counts():
    n=0
    for d in (3,4):
        G=list(permutations(range(d))); one=tuple(range(d))
        def mul(a,b): return tuple(a[i] for i in b)
        def inv(a): return tuple(a.index(i) for i in range(d))
        for g in G:
            U={one}; h=g
            while h!=one: U.add(h); h=mul(h,g)
            centralizer=sum(mul(b,g)==mul(g,b) for b in G)
            C={mul(mul(b,g),inv(b)) for b in G}
            cosets={frozenset(mul(b,h) for h in U) for b in G}
            for a in G:
                count=sum(mul(mul(inv(b),a),b)==g for b in map(lambda c:next(iter(c)),cosets))
                assert count*len(U)==(centralizer if a in C else 0)
                n+=1
    return n

def structure(path):
    s=Path(path).read_text(); ch=s.split(r'\paperchapter{高位数位的整数电路与证明的完成}',1)[1].split(r'\clearpage\section*{附录',1)[0]
    assert len(re.findall(r'\\subsection\{',ch))==8
    for i in range(1,7): assert ch.count(r'\tag{20.'+str(i)+'}')==1
    for i in range(2,5): assert ch.count('原文引理20.'+str(i))==1
    assert s.count('原文推论A.1（短区间素理想下界）')==1
    refs=s.split(r'\section*{参考文献与原文索引}',1)[1]
    keys=re.findall(r'\\item\[\{\[([^]]+)\]\}\]',refs)
    assert len(keys)==len(set(keys))==40
    print('structure: 8 subsections, 6 formulas, 3 lemmas, appendix, 40 distinct references')

if __name__=='__main__':
    print('clock:',clock_checks())
    print('cut matrices:',matrix_checks())
    print('cyclic character sums:',orthogonality())
    print('lift counts:',lift_counts())
    structure(sys.argv[1] if len(sys.argv)>1 else 'main.tex')
