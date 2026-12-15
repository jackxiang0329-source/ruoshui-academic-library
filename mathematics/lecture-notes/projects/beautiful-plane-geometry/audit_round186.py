from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import combinations, product
from math import sin, cos, pi, sqrt
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'borsuksharp':'07c7f72bcb67280c867092a4aaf0d042469a0fd0','reuleaux':'c5caf2781154c1fd901d0208753a21e403da90cf','constantwidthdifference':'072f0466c7e5ca71098e9c68a238d25f6aea28f5','constantwidthcurvature':'4f4c27f3644a2eb52d6713f04693b3cf2529b7a4'}
counts={}; residual=0.; section='hash'; tol=1e-9

def ok(v):
    assert v,section
    counts[section]=counts.get(section,0)+1

def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,e); counts[section]=counts.get(section,0)+1

def unit(t):return complex(cos(t),sin(t))
def dot(a,b):return (a.conjugate()*b).real
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='247'
subsets=0; partitions=0
for n in [6,9,12]:
    def gap(i,j):return min((i-j)%n,(j-i)%n)
    for mask in range(1,1<<n):
        E=[i for i in range(n) if mask>>i&1];span=max((gap(i,j) for i,j in combinations(E,2)),default=0)
        arc=any(all((i-start)%n<=n//3 for i in E) for start in E)
        strict=any(all((i-start)%n<n//3 for i in E) for start in E)
        eqtri=len(E)==3 and all(gap(i,j)==n//3 for i,j in combinations(E,2))
        ok((span<=n//3)==(arc or eqtri));ok((span<n//3)==strict);subsets+=1
n=9
for color in product(range(3),repeat=n):
    spans=[max((min((i-j)%n,(j-i)%n) for i,j in combinations([k for k in range(n) if color[k]==c],2)),default=0) for c in range(3)]
    ok(max(spans)>=n//3-1);partitions+=1
ok(max(max((min((i-j)%n,(j-i)%n) for i,j in combinations(range(c*3,c*3+3),2)),default=0) for c in range(3))==n//3-1)
for r,s in product([0,.25,.5,.75,1],repeat=2):
    for k in range(13):ok(abs(r-s*unit(k*pi/18))<=sqrt(3)+tol)
section='248'
def vertices(d):return [1j*d/sqrt(3),d/sqrt(3)*unit(7*pi/6),d/sqrt(3)*unit(11*pi/6)]
def support(V,d,u):
    candidates=V+[a+d*u for a in V if all(abs(a+d*u-b)<=d+tol for b in V)]
    return max(candidates,key=lambda x:dot(x,u))
for d in [.5,1,2,5]:
    V=vertices(d);samples=[]
    for i,a in enumerate(V):
        b,c=V[(i+1)%3],V[(i+2)%3];p=(b-a)/d;q=(c-a)/d
        ck(abs(b-a),d);ck(dot(p,q),.5)
        for j in range(61):
            u=((60-j)*p+j*q);u/=abs(u);X=a+d*u;samples.append(X)
            ck(abs(X-a),d);ok(all(abs(X-z)<=d+tol for z in V));ck(support(V,d,u),X);ck(support(V,d,-u),a)
    for k in range(180):
        u=unit(k*pi/90);X=support(V,d,u);Y=support(V,d,-u);ck(dot(X-Y,u),d);ok(all(dot(z-X,u)<=tol*d for z in samples))
    ck(sqrt(3)*d*d/4+3*(pi*d*d/6-sqrt(3)*d*d/4),(pi-sqrt(3))*d*d/2)
section='249'
for d in [.5,1,2,5]:
    V=vertices(d);points=[support(V,d,unit(k*pi/90)) for k in range(180)]
    for k,X in enumerate(points):
        u=unit(k*pi/90);Y=points[(k+90)%180];ck(X-Y,d*u);ck(abs(X-Y),d)
        for Z in points[::5]:ok(abs(X-Z)<=d+tol)
    # Independent support evaluation on all differences of an arbitrary polygon.
    P=[0j,1+0j,1.5+.5j,.3+1j];D=[x-y for x in P for y in P]
    for k in range(36):
        u=unit(k*pi/18);ck(max(dot(x,u) for x in D),max(dot(x,u) for x in P)+max(dot(x,-u) for x in P))
section='250'
for d in [.5,1,2,5]:
    for f in [-.06,-.035,0,.035,.06]:
        e=d*f;h=lambda t:d/2+e*cos(3*t);hp=lambda t:-3*e*sin(3*t);rho=lambda t:d/2-8*e*cos(3*t)
        X=lambda t:(h(t)+1j*hp(t))*unit(t)
        C=lambda t:X(t)-rho(t)*unit(t)
        pts=[X(k*pi/90) for k in range(180)];length=0.;area=0.
        for k,p in enumerate(pts):
            t=k*pi/90;u=unit(t);ok(rho(t)>0);ck(h(t)+h(t+pi),d);ck(rho(t)+rho(t+pi),d);ck(p-X(t+pi),d*u);ck(C(t),C(t+pi));ck(dot(p,u),h(t));ok(all(dot(q-p,u)<=tol*d for q in pts[::5]));length+=rho(t)*pi/90;area+=h(t)*rho(t)*pi/180
        ck(length,pi*d);ck(area,pi*(d*d/4-4*e*e))
# Exact pictured case and area coefficient.
e=F(7,100);p=1+e;q=-1+e;rp=1-8*e;rq=1+8*e
ok(p-rp==q+rq==F(63,100));ok(rp==F(44,100) and rq==F(156,100));ok(rp+rq==2);ok(1-4*e*e==F(2451,2500))
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol,'circle_subsets':subsets,'circle_partitions':partitions}))
