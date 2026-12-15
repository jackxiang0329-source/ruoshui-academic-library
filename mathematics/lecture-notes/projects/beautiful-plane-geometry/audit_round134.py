"""Exact finite regressions for classical geometry; not a general proof."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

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
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def foot(p,a,b):
    v=sub(b,a)
    return add(a,scale(dot(sub(p,a),v)/norm(v),v))
def unit(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))
units=[unit(F(j,5)) for j in range(-5,6)]+[(F(-1),F(0))]
# 005: projection formula and exact Simson equivalence, including vertex cases.
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def proj(p,a,b): return scale(F(1,2),sub(add(add(p,a),b),mul(mul(a,b),conj(p))))
simson=0
for a,b,c in combinations(units,3):
    for p in units+[(F(0),F(0)),(F(2),F(1)),(F(1,2),F(-1,3))]:
        d,e,f=proj(p,b,c),proj(p,c,a),proj(p,a,b)
        check((d,e,f)==(foot(p,b,c),foot(p,c,a),foot(p,a,b)))
        check((cross(sub(d,e),sub(f,e))==0)==(norm(p)==1))
        check(not (d==e==f))
        simson+=1
# 011: exact chord parameters using non-unit directions (scaled Vieta).
butterfly=excluded=axis_cases=0
for h,R in [(F(0),F(5)),(F(3),F(5)),(F(-4),F(5))]:
    p2=R*R-h*h
    pts=[add((F(0),h),scale(R,u)) for u in units]
    if h==3: pts += [(F(4),F(0)),(F(-4),F(0))]
    if h==-4: pts += [(F(3),F(0)),(F(-3),F(0))]
    for e,f in combinations(pts,2):
        delta=cross(e,f)
        if delta==0: continue
        s=(F(1),-p2/norm(e)); t=(F(1),-p2/norm(f))
        check(sum(s)==2*h*e[1]/norm(e) and sum(t)==2*h*f[1]/norm(f))
        for order in (t,t[::-1]):
            den=[v*f[1]-u*e[1] for u,v in zip(s,order)]
            if 0 in den:
                excluded+=1; continue
            xs=[u*v*delta/d for u,v,d in zip(s,order,den)]
            check(sum(xs)==0)
            for u,v,x in zip(s,order,xs):
                check(cross(sub((x,F(0)),scale(u,e)),sub(scale(v,f),scale(u,e)))==0)
            butterfly+=1
            axis_cases+=0 in e or 0 in f
# 013: weighted distance identity; singleton and repeated points allowed.
weighted=0
for n in (1,2,3):
    for ps in product([(F(0),F(0)),(F(1),F(2)),(F(-1),F(1))],repeat=n):
        for ws in product((F(1),F(2),F(3)),repeat=n):
            W=sum(ws); G=tuple(sum(w*p[i] for w,p in zip(ws,ps))/W for i in range(2))
            for P in ((F(0),F(0)),(F(3),F(-2))):
                lhs=sum(w*norm(sub(P,p)) for w,p in zip(ws,ps))
                rhs=W*norm(sub(P,G))+sum(ws[i]*ws[j]*norm(sub(ps[i],ps[j])) for i,j in combinations(range(n),2))/W
                check(lhs==rhs); weighted+=1
# 015: square and hexagon moments; coordinates (x,y) mean (x,sqrt(3)*y) for hexagon.
moments=0
for vs,kappa in [([(1,0),(0,1),(-1,0),(0,-1)],1), ([(1,0),(F(1,2),F(1,2)),(F(-1,2),F(1,2)),(-1,0),(F(-1,2),F(-1,2)),(F(1,2),F(-1,2))],3)]:
    sq=lambda p:p[0]**2+kappa*p[1]**2
    n=len(vs)
    for P in product([F(j,3) for j in range(-5,6)],repeat=2):
        for k in range(1,n):
            check(sum(sq(sub(P,v))**k for v in vs)==n*sum(comb(k,l)**2*sq(P)**(k-l) for l in range(k+1)))
            moments+=1
# 016: inverse tangent from auxiliary circle, tangency and perpendicular foot.
feet=0
for a,b,c in [(F(5),F(3),F(4)),(F(13),F(12),F(5))]:
    for U in units:
        H=scale(a,U); focus=(c,F(0)); N=sub(H,focus); h=dot(N,H)
        support=a*a*N[0]**2+b*b*N[1]**2
        check(h>0 and h*h==support)
        T=(a*a*N[0]/h,b*b*N[1]/h)
        check(T[0]**2/a**2+T[1]**2/b**2==1 and dot(N,T)==h)
        check(add(focus,scale((h-dot(N,focus))/norm(N),N))==H)
        feet+=1
# 020: explicit affine dependence elimination in four point sets.
affine=0
for ps in combinations([(F(x),F(y)) for x,y in product(range(3),repeat=2)],4):
    lam=[]
    for j in range(4):
        a,b,c=[p for i,p in enumerate(ps) if i!=j]
        lam.append((-1)**j*cross(sub(b,a),sub(c,a)))
    if not any(lam): continue
    check(sum(lam)==0 and all(sum(l*p[i] for l,p in zip(lam,ps))==0 for i in range(2)))
    for weights in [(1,1,1,1),(1,2,3,4),(4,3,2,1)]:
        ts=[F(w,sum(weights)) for w in weights]; d=min(t/l for t,l in zip(ts,lam) if l>0)
        new=[t-d*l for t,l in zip(ts,lam)]
        check(min(new)==0 and sum(new)==1 and d>0)
        check(all(sum(t*p[i] for t,p in zip(ts,ps))==sum(t*p[i] for t,p in zip(new,ps)) for i in range(2)))
        affine+=1
print(f'round134: {count} exact assertions passed')
print(f'simson={simson}; butterfly={butterfly}; excluded={excluded}; axis={axis_cases}; weighted={weighted}; moments={moments}; feet={feet}; affine={affine}')
