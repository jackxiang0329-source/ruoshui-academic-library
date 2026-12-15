"""Exact finite regressions for 221, 223, 229, 231, 235, 238; not a proof."""
from fractions import Fraction as F
from itertools import product

count = 0
def check(ok):
    global count
    assert ok, count
    count += 1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def foot(p,a,b):
    v=sub(b,a); t=F(dot(sub(p,a),v),norm(v))
    return add(a,scale(t,v)),t

# Positive rational sine/cosine pairs; distinct, no endpoints.
pairs=[(F(2*t,1+t*t),F(1-t*t,1+t*t)) for t in (F(i,31) for i in range(1,31))]
# 221: strictly nested circles, rational normal, rational chord length.
# Choose r=h and I=s*v, so the chord distance is h. R=1.
for h,L in pairs:
    for n in [(F(1),F(0)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]:
        v=(-n[1],n[0])
        for j in range(-9,10):
            s=F(j,10)*(1-h); I=scale(s,v)
            K=add(I,scale(h,n))
            Xm=add(scale(h,n),scale(-L,v)); Xp=add(scale(h,n),scale(L,v))
            check(abs(s)+h<1 and L>0)
            check(norm(Xm)==norm(Xp)==1 and norm(K)<1)
            for X,sgn in [(Xm,-1),(Xp,1)]:
                t=dot(sub(X,I),v)
                check(sgn*t>0 and t*t==norm(sub(X,I))-h*h)
                check(dot(sub(X,I),n)==h)

# 223: construct a cyclic kite satisfying Fuss's condition, check every foot.
for p,q in pairs:
    if p<q: p,q=q,p
    d=(p-q)/(p+q); r=2*p*q/(p+q)
    I=(d,F(0)); A=(F(1),F(0)); C=(F(-1),F(0))
    B=(1-2*q*q,2*p*q); D=(B[0],-B[1]); verts=[A,B,C,D]
    check(0<=d<1 and 0<r<1-d)
    check(1/(1-d)**2+1/(1+d)**2==1/r**2)
    check(all(norm(X)==1 for X in verts))
    check(all(cross(sub(verts[(i+1)%4],verts[i]),sub(verts[(i+2)%4],verts[(i+1)%4]))>0 for i in range(4)))
    for U,V in zip(verts,verts[1:]+verts[:1]):
        H,t=foot(I,U,V)
        check(0<t<1 and norm(sub(H,I))==r*r)
        check(cross(sub(V,U),sub(I,U))>0)

# 229: actual feet and distances for angle chains with rational data.
for sn,cs in pairs:
    ratio=(1+sn)/(1-sn)
    for base in [F(1,3),F(1),F(7,2)]:
        ts=[base*ratio**j for j in range(6)]
        for t in ts:
            for U in [(cs,sn),(cs,-sn)]:
                H,k=foot((t,F(0)),(F(0),F(0)),U)
                check(k>0 and norm(sub(H,(t,F(0))))==(t*sn)**2)
        for i,j in product(range(6),repeat=2):
            if j<=i: continue
            check((ts[j]-ts[i]==sn*(ts[j]+ts[i]))==(j==i+1))
            check(ts[j]-ts[i]>=sn*(ts[j]+ts[i]))

# 231: normalized chord endpoints, small circle and inverse contact.
for b,l in pairs:
    for j in range(-9,10):
        k=F(j,10)*l; rho=(1-b*b-k*k)/(2*b)
        P=(k,b+rho); K=(k,b); O=(F(0),1/(2*b)); R=1/(2*b)
        T=scale(1/norm(K),K)
        check(0<b<1 and rho>0 and rho<R)
        check(norm(P)==1+rho*rho and norm(sub(P,O))==(R-rho)**2)
        check(norm(sub(T,O))==R*R and norm(sub(T,P))==rho*rho)
        check(cross(sub(T,O),sub(T,P))==0)

# 235: external tangent circle centers on both connected portions and other cases.
for r,j,x in product(range(1,8),range(-8,9),range(-10,11)):
    if j+r==0:
        check((x*x+j*j-r*r==0)==(x==0)); continue
    y=F(x*x+j*j-r*r,2*(j+r))
    if j>r: allowed=True
    elif j==r: allowed=x!=0
    elif j>-r: allowed=x*x>r*r-j*j
    else: allowed=False
    check((y>0)==allowed)
    if allowed: check(x*x+(y-j)**2==(y+r)**2)

# 238: inverse focus/directrix criterion for standard parabola.
for p,y in product([F(i,3) for i in range(1,31)],[F(j,4) for j in range(-30,31)]):
    x=y*y/(4*p)
    check(x>=0 and x+p>0)
    check((x-p)**2+y*y==(x+p)**2)
print(f'round130: {count} exact assertions passed')
