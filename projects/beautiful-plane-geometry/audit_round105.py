"""Deterministic numerical regression checks for geometry review round 105.
Uses only the Python standard library. These checks supplement, not replace,
the symbolic proofs in main.tex.
"""
import math
import random

random.seed(105)
checks = 0

def ok(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def mul(k,a): return (k*a[0],k*a[1])
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return math.hypot(a[0],a[1])
def dist(a,b): return norm(sub(a,b))
def rot(v,t):
    c,s=math.cos(t),math.sin(t)
    return (c*v[0]-s*v[1],s*v[0]+c*v[1])
def line_inter(p,u,q,v):
    den=cross(u,v)
    if abs(den)<1e-13: raise AssertionError('unexpected parallel rays')
    t=cross(sub(q,p),v)/den
    return add(p,mul(t,u))
def bary(P,A,B,C):
    u=sub(B,A); v=sub(C,A); w=sub(P,A)
    den=cross(u,v)
    y=cross(w,v)/den; z=cross(u,w)/den
    return (1-y-z,y,z)
def angle_at(P,Q,R):
    u=sub(P,Q); v=sub(R,Q)
    return math.acos(max(-1,min(1,dot(u,v)/(norm(u)*norm(v)))))
def incircle(P,Q,R):
    a=dist(Q,R); b=dist(P,R); c=dist(P,Q)
    area=abs(cross(sub(Q,P),sub(R,P)))/2
    center=mul(1/(a+b+c),add(add(mul(a,P),mul(b,Q)),mul(c,R)))
    return center,2*area/(a+b+c)
def triangulations(i,j):
    if j-i<2: return [[]]
    out=[]
    for k in range(i+1,j):
        for left in triangulations(i,k):
            for right in triangulations(k,j):
                out.append(left+right+[(i,k,j)])
    return out

# 219: all triangulations of random cyclic convex polygons, n=3,...,8.
japanese_cases=0
for n in range(3,9):
    for rep in range(18):
        rng=random.Random(1000+n*100+rep)
        gaps=[rng.expovariate(1) for _ in range(n)]
        total=sum(gaps); gaps=[2*math.pi*g/total for g in gaps]
        angles=[]; acc=0.0
        for gap in gaps:
            angles.append(acc); acc+=gap
        pts=[(math.cos(t),math.sin(t)) for t in angles]
        target=sum(math.cos(g/2) for g in gaps)-(n-2)
        sums=[]
        for tr in triangulations(0,n-1):
            sums.append(sum(incircle(pts[i],pts[j],pts[k])[1] for i,j,k in tr))
        ok(max(sums)-min(sums)<2e-10, f'219 flip invariance n={n}, rep={rep}')
        ok(abs(sums[0]-target)<2e-10, f'219 closed formula n={n}, rep={rep}')
        japanese_cases+=1

# 263: construct the three exterior triangles and test the barycentric certificate.
jacobi_cases=0
for rep in range(500):
    A=(0.0,0.0); B=(random.uniform(1,4),0.0)
    C=(random.uniform(-.7,3.5),random.uniform(.6,4.0))
    if cross(sub(B,A),sub(C,A))<=.15: continue
    Aang=angle_at(B,A,C); Bang=angle_at(A,B,C); Cang=angle_at(A,C,B)
    ta=random.uniform(.025,min(.35,(math.pi-Aang)*.35))
    tb=random.uniform(.025,min(.35,(math.pi-Bang)*.35))
    tc=random.uniform(.025,min(.35,(math.pi-Cang)*.35))
    D=line_inter(B,rot(sub(C,B),-tb),C,rot(sub(B,C),tc))
    E=line_inter(C,rot(sub(A,C),-tc),A,rot(sub(C,A),ta))
    F=line_inter(A,rot(sub(B,A),-ta),B,rot(sub(A,B),tb))
    a=dist(B,C); b=dist(C,A); c=dist(A,B)
    wa=a*math.sin(ta)/math.sin(Aang+ta)
    wb=b*math.sin(tb)/math.sin(Bang+tb)
    wc=c*math.sin(tc)/math.sin(Cang+tc)
    db=bary(D,A,B,C); eb=bary(E,A,B,C); fb=bary(F,A,B,C)
    ok(db[1]>0 and db[2]>0 and eb[2]>0 and eb[0]>0 and fb[0]>0 and fb[1]>0,'263 exterior barycentric positivity')
    ok(abs(db[1]/db[2]-wb/wc)<2e-8,'263 D ratio')
    ok(abs(eb[2]/eb[0]-wc/wa)<2e-8,'263 E ratio')
    ok(abs(fb[0]/fb[1]-wa/wb)<2e-8,'263 F ratio')
    Pxy=add(add(mul(wa/(wa+wb+wc),A),mul(wb/(wa+wb+wc),B)),mul(wc/(wa+wb+wc),C))
    for X,Y in ((A,D),(B,E),(C,F)):
        ok(abs(cross(sub(Y,X),sub(Pxy,X)))/dist(X,Y)<2e-8,'263 common point')
    jacobi_cases+=1

# 071: four incenters of a cyclic quadrilateral form a rectangle.
angles=[math.radians(t) for t in (15,105,205,310)]
quad={k:(3*math.cos(t),3*math.sin(t)) for k,t in zip('ABCD',angles)}
centers={tri:incircle(*(quad[k] for k in tri))[0] for tri in ('ABC','ABD','ACD','BCD')}
P,Q,R,S=(centers[k] for k in ('ABC','ABD','ACD','BCD'))
ok(dist(add(P,R),add(Q,S))<1e-10,'071 diagonals share midpoint')
ok(abs(dot(sub(Q,P),sub(R,Q)))<1e-10,'071 adjacent sides perpendicular')
M=(3*math.cos(math.radians(60)),3*math.sin(math.radians(60)))
N=(3*math.cos(math.radians(155)),3*math.sin(math.radians(155)))
Karc=(3*math.cos(math.radians(257.5)),3*math.sin(math.radians(257.5)))
L=(3*math.cos(math.radians(342.5)),3*math.sin(math.radians(342.5)))
ok(abs(dot(sub(Karc,M),sub(L,N)))<1e-10,'071 arc-midpoint axes perpendicular')

# 219 illustration: all six displayed incenter circles match the six triangles.
pent={
'A':(1.642073905,.439992377),'B':(.295201902,1.67417318),
'C':(-1.472243186,.85),'D':(-1.302275553,-1.092738936),
'E':(.718451045,-1.540723238)}
expected={
'ABC':((.208157781,1.108638446),.475762098),
'ACD':((-.686663817,.029373085),.711067654),
'ADE':((.387803252,-.870235841),.583028888),
'BCD':((-.939738845,.542558475),.503682707),
'BDE':((-.154734266,-.587808685),.741334781),
'BEA':((1.003770327,.313025901),.524841152)}
for q in pent.values(): ok(abs(norm(q)-1.7)<2e-8,'219 vertices lie on common circle')
for tri,(ctr,r) in expected.items():
    actual,rad=incircle(*(pent[k] for k in tri))
    ok(dist(actual,ctr)<2e-8 and abs(rad-r)<2e-8,'219 figure incircle '+tri)

# 264: random triangles and t in [0,1], explicit P_t lies on all three cevians.
kariya_cases=0
for rep in range(300):
    A=(0.0,0.0); B=(random.uniform(1,5),0.0)
    C=(random.uniform(-.8,4.2),random.uniform(.8,4.5))
    if cross(sub(B,A),sub(C,A))<=.2: continue
    a=dist(B,C); b=dist(C,A); c=dist(A,B); s=(a+b+c)/2
    x=s-a; y=s-b; z=s-c
    I=mul(1/(a+b+c),add(add(mul(a,A),mul(b,B)),mul(c,C)))
    def foot(P,X,Y):
        v=sub(Y,X); return add(X,mul(dot(sub(P,X),v)/dot(v,v),v))
    D=foot(I,B,C); E=foot(I,C,A); F=foot(I,A,B)
    t=random.random()
    Dt=add(mul(1-t,I),mul(t,D)); Et=add(mul(1-t,I),mul(t,E)); Ft=add(mul(1-t,I),mul(t,F))
    u=(1-t)*a*b/(2*s)+t*z
    v=(1-t)*a*c/(2*s)+t*y
    w=(1-t)*b*c/(2*s)+t*x
    Pbar=(u*v,u*w,v*w); sm=sum(Pbar); Pbar=tuple(q/sm for q in Pbar)
    Pxy=add(add(mul(Pbar[0],A),mul(Pbar[1],B)),mul(Pbar[2],C))
    for X,Y in ((A,Dt),(B,Et),(C,Ft)):
        ok(abs(cross(sub(Y,X),sub(Pxy,X)))/dist(X,Y)<3e-8,'264 explicit barycentric concurrence')
    ok(min(Pbar)>0,'264 point remains interior')
    kariya_cases+=1

# 264 endpoints: t=0 is the incenter; t=1 is the Gergonne point.
for t in (0.0,1.0):
    a,b,c=13.0,14.0,15.0; s=(a+b+c)/2; x=s-a; y=s-b; z=s-c
    u=(1-t)*a*b/(2*s)+t*z; v=(1-t)*a*c/(2*s)+t*y; w=(1-t)*b*c/(2*s)+t*x
    got=(u*v,u*w,v*w)
    expected=(a,b,c) if t==0 else (y*z,x*z,x*y)
    ratios=[got[i]/expected[i] for i in range(3)]
    ok(max(ratios)-min(ratios)<1e-12,'264 endpoint')

# 085: displayed Kiepert construction has equal legs and common cevians.
A=(-.7,2.3); B=(-2.,0.); C=(2.5,0.); D=(.25,-.99); E=(1.406,1.854); F=(-1.856,1.436); X=(-.30265257,.92392312)
for P0,Q0,R0 in ((B,D,C),(C,E,A),(A,F,B)):
    ok(abs(dist(P0,Q0)-dist(R0,Q0))<1e-10,'085 equal isosceles legs')
for P0,Q0 in ((A,D),(B,E),(C,F)):
    ok(abs(cross(sub(Q0,P0),sub(X,P0)))/dist(P0,Q0)<2e-8,'085 concurrence')

# 078: equilateral equality example has circumradius d/sqrt(3).
V=[(2*math.cos(t),2*math.sin(t)) for t in (math.pi/2,7*math.pi/6,11*math.pi/6)]
d=max(dist(V[i],V[j]) for i in range(3) for j in range(i))
ok(abs(d/math.sqrt(3)-2)<1e-12,'078 sharp equality construction')

# 300: the plotted point belongs to all three constraint disks.
centres=((0.,0.),(2.,0.),(1.,1.6)); Q=(1.,.6); radius=1.4
for centre in centres: ok(dist(Q,centre)<radius,'300 common point lies in all disks')

print({'assertions_passed':checks,'japanese_polygon_cases':japanese_cases,'jacobi_random_cases':jacobi_cases,'kariya_random_cases':kariya_cases})
