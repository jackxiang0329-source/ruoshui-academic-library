"""Round 139 finite exact regressions; not a replacement for proofs."""
from fractions import Fraction as F
from itertools import product, combinations
count=0
def check(ok):
    global count
    assert ok, count
    count+=1

def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def scale(k,a): return tuple(k*x for x in a)
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def foot(p,a,b):
    v=sub(b,a); t=dot(sub(p,a),v)/norm(v)
    return tuple(x+t*y for x,y in zip(a,v))
# 102: circle inversion and strict external tangent discriminant.
circles=[((F(x),F(y)),F(r,2)) for x,y,r in product(range(-2,3),range(-2,3),range(1,4)) if x*x+y*y>F(r*r,4)]
tangents=0
for (u,r),(v,s) in combinations(circles,2):
    t2=norm(sub(u,v))-(r-s)**2
    if t2<=0: continue
    k,j=norm(u)-r*r,norm(v)-s*s
    ui,vi=scale(1/k,u),scale(1/j,v)
    ri,si=r/k,s/j
    ti2=norm(sub(ui,vi))-(ri-si)**2
    check(ti2==t2/(k*j) and ti2>0)
    check(ti2/(ri*si)==t2/(r*s)); tangents+=1
# 109: disjoint coaxial circles, limiting point inversion, both branches.
coaxial=0
for a,t in product([F(1,2),F(1),F(2)], [F(j,3) for j in range(-20,21)]):
    if abs(t)<=a: continue
    p=2*a*(t+a); r2=t*t-a*a
    check((t+a)/p==1/(2*a))
    check(r2/p**2==(t-a)/(4*a*a*(t+a)))
    coaxial+=1
# 113: exact positive Nagel barycentric weights and Ceva ratios.
nagel=0
for a,b,c in product(range(1,16),repeat=3):
    if 2*max(a,b,c)>=a+b+c: continue
    s=F(a+b+c,2); w=[(s-x)/s for x in (a,b,c)]
    check(sum(w)==1 and min(w)>0)
    check(all(q==1-F(x)/s for q,x in zip(w,(a,b,c))))
    check(w[2]/w[1]*w[0]/w[2]*w[1]/w[0]==1); nagel+=1
# 115: orthic triangle feet, orientation, internal bisector and equal distances.
orthic=0
for u,v,h in product(range(1,12),repeat=3):
    if h*h<=u*v: continue
    u,v,h=map(F,(u,v,h)); A=(-u,F(0)); B=(F(0),h); C=(v,F(0)); E=(F(0),F(0)); H=(F(0),u*v/h)
    D=scale(v/(v*v+h*h),(h*h-u*v,h*(u+v)))
    G=scale(u/(u*u+h*h),(-(h*h-u*v),h*(u+v)))
    check(D==foot(A,B,C) and G==foot(C,A,B))
    check(D[0]>0 and G[0]<0 and D[1]>0 and G[1]>0 and cross(D,G)!=0)
    check(D[0]*G[1]+G[0]*D[1]==0)
    check(dot(sub(H,A),sub(C,B))==0 and dot(sub(H,C),sub(B,A))==0)
    # H lies strictly on the same side of each edge as the opposite vertex.
    for p,q,r in [(D,E,G),(E,G,D),(G,D,E)]:
        check(cross(sub(q,p),sub(H,p))*cross(sub(q,p),sub(r,p))>0)
    orthic+=1
# 119: rational intersecting circles through P=(0,0), Q=(2,0).
# Circle center (1,v), equation x^2+y^2-2x-2vy=0.
reim=0
for v,w,m,n in product(range(-3,4),repeat=4):
    if v==w: continue
    v,w,m,n=map(F,(v,w,m,n)); P=(F(0),F(0)); Q=(F(2),F(0))
    def second(center,slope,at_q):
        x=F(2) if at_q else F(0)
        t=(2-2*x+2*center*slope)/(1+slope*slope)
        return (x+t,slope*t)
    A,B=second(v,m,False),second(w,m,False)
    C,D=second(v,n,True),second(w,n,True)
    if len({P,Q,A,C})!=4 or len({P,Q,B,D})!=4: continue
    check(cross(sub(C,A),sub(D,B))==0); reim+=1
# 120: projective real-line specialization of normalization, including infinity.
# A projective point (x,y) represents x/y; y=0 is infinity.
def wedge(p,q): return cross(p,q)
def normal(a,b,c,z): return (wedge(z,a)*wedge(b,c),wedge(z,c)*wedge(b,a))
points=[(F(i),F(1)) for i in range(-4,5)]+[(F(1),F(0))]
normalizations=0
for a,b,c in product(points,repeat=3):
    if len({a,b,c})!=3: continue
    z0,z1,zi=(normal(a,b,c,z) for z in (a,b,c))
    check(z0[0]==0 and z0[1]!=0)
    check(z1[0]==z1[1]!=0)
    check(zi[1]==0 and zi[0]!=0)
    normalizations+=1
factorizations=0
for a,b,c,d in product(range(-3,4),repeat=4):
    if not c or a*d==b*c: continue
    a,b,c,d=map(F,(a,b,c,d))
    for z in (F(-2),F(-1,3),F(0),F(2)):
        if c*z+d==0: continue
        check((a*z+b)/(c*z+d)==a/c+(b*c-a*d)/(c*c)/(z+d/c))
        factorizations+=1
print(f'round139: {count} exact assertions passed')
print(f'tangents={tangents}; coaxial={coaxial}; nagel={nagel}; orthic={orthic}; reim={reim}; normalizations={normalizations}; factorizations={factorizations}')
