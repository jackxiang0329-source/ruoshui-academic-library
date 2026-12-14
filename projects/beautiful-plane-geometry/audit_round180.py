from pathlib import Path
from hashlib import sha1
from math import sqrt, atan, asin, pi
from cmath import exp
from fractions import Fraction as F
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'fuss':'5b4a66bb9554814572861d2ee40fdeb24fc8a0d2','bicentrictangents':'f4e3afe6f2bd370bfd24676efc8ae8ceec194afa','bicentricbounds':'f2b176ecf02442f8cd89b64ddf9429043feead7e','apolloniusquadratic':'e07cb1a4be103f00fe04c3de533ef2fccb5c84f8'}
counts={}; residual=0.; section='hash'; tol=1e-9
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,float(e)); counts[section]=counts.get(section,0)+1
def ok(v): ck(int(v),1)
def dot(a,b): return (a.conjugate()*b).real
def cross(a,b): return (a.conjugate()*b).imag
def area(T): return sum(cross(T[i],T[(i+1)%len(T)]) for i in range(len(T)))/2
def circum(A,B,C):
    u=B-A;v=C-A;return A+1j*(abs(v)**2*u-abs(u)**2*v)/(2*cross(u,v))
def step(A,I,r):
    v=I-A;u=v/abs(v)*exp(-1j*asin(r/abs(v)));B=A-2*dot(A,u)*u
    ck(abs(B),1);ck(cross(u,I-A),r);ok(0<dot(I-A,u)<abs(B-A));return B
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='223'
T=[2j,-1+0j,-.5j,1+0j];O=.75j;I=1j/3;R=1.25;r=sqrt(5)/3;d=abs(I-O)
ck(d,5/12);ck(1/(R-d)**2+1/(R+d)**2,1/r**2)
for A,B in zip(T,T[1:]+T[:1]):
    ck(abs(A-O),R);ck(abs(cross(B-A,I-A))/abs(B-A),r);ok(0<dot(I-A,B-A)<abs(B-A)**2)
for d in [0,.1,.25,.5,.75,.9]:
    r=(1-d*d)/sqrt(2*(1+d*d));ok(r+d<1);ck(1/(1-d)**2+1/(1+d)**2,1/r**2);ck(d*d,1+r*r-r*sqrt(4+r*r))
    for k in range(24):
        A=exp(2j*pi*k/24);B=step(A,d+0j,r);C=step(B,d+0j,r);D=step(C,d+0j,r);E=step(D,d+0j,r);ck(E,A);ok(area([A,B,C,D])>0)
section='224'
for r in [.5,1,2]:
    for x in [.3,.7,1,2,4]:
        for y in [.4,1,1.7,3]:
            lengths=[x,y,r*r/x,r*r/y];angles=[2*atan(t/r) for t in lengths];ck(sum(angles),2*pi)
            a=0;T=[];P=[]
            for delta in angles:
                T.append(r*exp(1j*(a+delta/2))/__import__('math').cos(delta/2));a+=delta;P.append(r*exp(1j*a))
            O=circum(*T[:3]);R=abs(T[0]-O);ck(abs(T[3]-O),R)
            for i,A in enumerate(T):
                ck(abs(A-P[i]),lengths[i]);ck(abs(A-P[i-1]),lengths[i]);ck(dot(A-P[i],P[i]));ck(dot(A-P[i-1],P[i-1]))
            ck(sum(abs(T[i]-T[i-1]) for i in range(4)),2*sum(lengths));ck(lengths[0]*lengths[2],r*r);ck(lengths[1]*lengths[3],r*r)
            section='225';s=sum(lengths);K=area(T);ck(K,r*s);ok(R+1e-12>=sqrt(2)*r);ok(s+1e-12>=4*r);ok(K+1e-12>=4*r*r);ok(K<=2*R*R+1e-12)
            if x==r and y==r:ck(R,sqrt(2)*r);ck(s,4*r);ck(K,4*r*r);ck(K,2*R*R)
            else:ok(R>sqrt(2)*r);ok(s>4*r);ok(K>4*r*r);ok(K<2*R*R)
            section='224'
section='226'
# Exact linear branch from the book, with rational elimination coefficients.
C=[(F(0),F(0)),(F(3),F(4)),(F(0),F(6))];r=[F(4),F(1),F(4)]
U=(F(8,3),F(3));V=(F(1),F(0));rho=F(1,24);X=(F(65,24),F(3))
def sq(p):return sum(t*t for t in p)
def sub(p,q):return tuple(a-b for a,b in zip(p,q))
ok(sq(V)-1==0);ok(2*(sum(a*b for a,b in zip(U,V))-r[0])==F(-8,3));ok(sq(U)-r[0]**2==F(1,9))
for c,s in zip(C,r):ok(sq(sub(X,c))==(rho+s)**2)
# Symmetric plotted example, and non-collinear circles generated with a known tangent solution.
for rho in [2/sqrt(3)-1,.2,.7,1,2]:
    for rs in [(1,1,1),(.5,1,2),(2,3,1)]:
        for eps in [(1,1,1),(-1,1,1),(1,-1,-1)]:
            X=.3+.2j;C=[X+abs(rho+e*r)*exp(2j*pi*i/3) for i,(e,r) in enumerate(zip(eps,rs))]
            if abs(cross(C[1]-C[0],C[2]-C[0]))<1e-10 or any(abs(X-c)<1e-10 for c in C):continue
            a,b=C[1]-C[0],C[2]-C[0]
            def solve(f,g):return (f*b.imag-g*a.imag+1j*(a.real*g-b.real*f))/cross(a,b)
            U=solve(*[(abs(C[i])**2-abs(C[0])**2-rs[i]**2+rs[0]**2)/2 for i in [1,2]])
            V=solve(*[-(eps[i]*rs[i]-eps[0]*rs[0]) for i in [1,2]])
            ck(U+rho*V,X);A=abs(V)**2-1;B=2*(dot(U-C[0],V)-eps[0]*rs[0]);D=abs(U-C[0])**2-rs[0]**2;ck(A*rho*rho+B*rho+D)
            for c,s,e in zip(C,rs,eps):ck(abs(X-c)**2,(rho+e*s)**2)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
