"""Exact rational tangent constraints and finite count regression; not a proof."""
from fractions import Fraction as F
from itertools import product
count=0
cases={k:0 for k in range(5)}
for r,s,d in product(range(1,21),repeat=3):
    signs=[r-s,r+s]
    ns=[2 if d>abs(t) else int(d==abs(t)) for t in signs]
    expected=4 if d>r+s else 3 if d==r+s else 2 if d>abs(r-s) else 1 if d==abs(r-s) else 0
    assert sum(ns)==expected
    cases[expected]+=1;count+=1
    for e,t,k in zip((1,-1),signs,ns):
        x=F(t,d);y2=1-x*x
        assert k==(2 if y2>0 else int(y2==0));count+=1
        if k:
            # y is formal, with y*y=y2. Tangency and squared length identities.
            vx=d+(e*s-r)*x;vy=e*s-r
            assert d*x==t;count+=1
            assert x*vx+vy*y2==0;count+=1
            assert vx*vx+vy*vy*y2==d*d-t*t;count+=1
            assert r*r*(x*x+y2)==r*r and s*s*(x*x+y2)==s*s;count+=1
            if t:
                assert x*F(r*d,t)==r;count+=1
            else:
                assert e==1 and r==s and x==0;count+=1
assert all(cases.values())
print(f'round123: {count} exact assertions, tangent-count cases={cases}')
