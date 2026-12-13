"""Round 138 finite exact regressions; not a substitute for general proofs."""
from fractions import Fraction as F
from itertools import product, combinations
count=0

def check(ok):
    global count
    assert ok, count
    count+=1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def inv(a): return scale(1/norm(a),conj(a))
def unit(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))
# 082: nonzero-coordinate isotomic involution and approach to vertex A.
isotomic=0
for l,m,n in product([-3,-2,-1,1,2,3],repeat=3):
    for t in [F(1,100),F(-1,100),F(1,1000),F(-1,1000)]:
        x,y,z=t,F(n),-(l*t+m*n)/F(n)
        if z==0: continue
        X,Y,Z=1/x,1/y,1/z
        check(l*x+m*y+n*z==0)
        check(l*Y*Z+m*Z*X+n*X*Y==0)
        check((1/X,1/Y,1/Z)==(x,y,z))
        check(t*X==1 and abs(t*Y)<=abs(t) and abs(t*Z)<2*abs(t))
        isotomic+=1
# 083: exact orthocenter of three points on xy=1.
hyperbola=0
for u,v,w in combinations([F(i,3) for i in range(-9,10) if i],3):
    A,B,C=(u,1/u),(v,1/v),(w,1/w)
    H=(-1/(u*v*w),-u*v*w)
    check(H[0]*H[1]==1)
    for P,Q,R in ((A,B,C),(B,C,A),(C,A,B)):
        check(dot(sub(H,P),sub(Q,R))==0)
    hyperbola+=1
# 090: exact intersection of two normalized Simson lines and envelope point.
units=[unit(F(i,7)) for i in range(-20,21)]+[(F(-1),F(0))]
def line(p,z):
    return sub(sub(z,mul(inv(p),conj(z))),scale(F(1,2),sub(p,mul(inv(p),inv(p)))))
intersections=envelope=0
for p,q in combinations(units,2):
    z=scale(F(1,2),add(add(p,q),inv(mul(p,q))))
    check(line(p,z)==(0,0)); check(line(q,z)==(0,0))
    intersections+=1
for p in units:
    z=add(p,scale(F(1,2),mul(inv(p),inv(p))))
    check(line(p,z)==(0,0))
    d=mul((F(0),F(1)),sub(p,mul(inv(p),inv(p))))
    check(d==mul(inv(p),conj(d)))
    envelope+=1
# 091: exact foot, tangent incidence and unique parameter.
parabola=0
for a,t in product([F(1,3),F(1),F(5,2),F(4)], [F(i,5) for i in range(-30,31)]):
    N=(F(1),-t); H=(F(0),a*t); T=(a*t*t,2*a*t); focus=(a,F(0))
    check(dot(N,H)+a*t*t==0 and dot(N,T)+a*t*t==0)
    check(H==sub(focus,scale((dot(N,focus)+a*t*t)/norm(N),N)))
    check(T[1]/(2*a)==t and H[1]/a==t)
    parabola+=1
# 098/099: finite tangents and reverse pedal construction; two excluded points.
tangents=pedals=excluded=0
for a,b,c in [(F(4),F(3),F(5)),(F(3),F(4),F(5)),(F(12),F(5),F(13))]:
    for t in [F(i,17) for i in range(-16,17)]:
        for sg in (-1,1):
            x=sg*a*(1+t*t)/(1-t*t); y=2*b*t/(1-t*t)
            N=(x/(a*a),-y/(b*b))
            check(a*a*N[0]**2-b*b*N[1]**2==1)
            check((a*a*N[0],-b*b*N[1])==(x,y))
            P,Q=(c,F(0)),(-c,F(0))
            H=add(P,scale((1-dot(P,N))/norm(N),N)); K=add(Q,scale((1-dot(Q,N))/norm(N),N))
            check(norm(H)==norm(K)==a*a)
            check((1-dot(P,N))*(1-dot(Q,N))==-b*b*norm(N))
            tangents+=1
    for H in [scale(a,u) for u in units]+[(a*a/c,a*b/c),(a*a/c,-a*b/c)]:
        focus=(c,F(0)); N=sub(H,focus); h=dot(N,H)
        check(h*h==a*a*N[0]**2-b*b*N[1]**2)
        if h==0:
            check(H[0]==a*a/c and abs(H[1])==a*b/c)
            excluded+=1; continue
        T=(a*a*N[0]/h,-b*b*N[1]/h)
        check(T[0]**2/(a*a)-T[1]**2/(b*b)==1 and dot(T,N)==h)
        check(add(focus,scale((h-dot(focus,N))/norm(N),N))==H)
        pedals+=1
print(f'round138: {count} exact assertions passed')
print(f'isotomic={isotomic}; hyperbola={hyperbola}; intersections={intersections}; envelope={envelope}; parabola={parabola}; tangents={tangents}; pedals={pedals}; excluded={excluded}')
