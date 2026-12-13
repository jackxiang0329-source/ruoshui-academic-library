"""Poncelet angle lifts and Monsky colouring: finite regression, not a proof."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, sin, acos, sqrt, pi, isclose

count = 0

def check(b):
    global count
    assert b, count
    count += 1

# Strictly nested offset, rotated ellipses: h and h' yield two lifts.
for a,b,cx,cy,rot in product((.2,.4,.6),(.15,.3),(-.1,0,.1),(-.1,.1),(0,.4,1.1)):
    for j in range(120):
        phi = 2*pi*j/120
        t = phi-rot
        D = sqrt(a*a*cos(t)**2+b*b*sin(t)**2)
        h = cx*cos(phi)+cy*sin(phi)+D
        hp = -cx*sin(phi)+cy*cos(phi)+(b*b-a*a)*sin(t)*cos(t)/D
        L = sqrt(1-h*h)
        tm,tp = phi-acos(h),phi+acos(h)
        dm,dp = 1+hp/L,1-hp/L
        sm,sp = -L-hp,L-hp
        check(abs(h)<1 and sm<0<sp)
        check(dm>0 and dp>0)
        check(isclose(dm,abs(sm)/L,abs_tol=1e-12) and isclose(dp,abs(sp)/L,abs_tol=1e-12))
        check(isclose(cos(tm-phi),h,abs_tol=1e-12) and isclose(cos(tp-phi),h,abs_tol=1e-12))
        check(0<tp-tm<2*pi)
        def T(theta):
            x,y=cos(theta)-cx,sin(theta)-cy
            u,v=x*cos(rot)+y*sin(rot),-x*sin(rot)+y*cos(rot)
            return sqrt((u/a)**2+(v/b)**2-1)
        check(isclose(dm/T(tm),dp/T(tp),rel_tol=1e-10,abs_tol=1e-12))

# Rational 2-adic norm: three-colour determinants, including dyadic points.
def v2(n):
    n=abs(n)
    return (n & -n).bit_length()-1

def norm(q):
    return F(0) if not q else F(2)**(v2(q.denominator)-v2(q.numerator))

def colour(p):
    return max(range(3), key=lambda i: (norm((*p,F(1))[i]),-i))

def det(p,q,r):
    return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])

pts=list(product([F(j,4) for j in range(-2,7)],repeat=2))
for p,q,r in combinations(pts,3):
    cs=[colour(x) for x in (p,q,r)]
    rw=sum({cs[i],cs[(i+1)%3]}=={0,2} for i in range(3))
    check(rw%2==(len(set(cs))==3))
    if len(set(cs))==3:
        check(norm(det(p,q,r))>=1)
        check(norm(det(p,q,r)/2)>=2)
# Edge subdivision parity, including rational points not at equal intervals.
for p,q in combinations(pts,2):
    seq=[p]+[tuple((1-t)*x+t*y for x,y in zip(p,q)) for t in (F(1,5),F(1,3),F(1,2),F(4,5))]+[q]
    cs=list(map(colour,seq))
    check(len(set(cs))<=2)
    check(sum({x,y}=={0,2} for x,y in zip(cs,cs[1:]))%2==({cs[0],cs[-1]}=={0,2}))
print(f'round124: {count} assertions passed (ellipse floating tolerance 1e-10; rational colouring exact)')
