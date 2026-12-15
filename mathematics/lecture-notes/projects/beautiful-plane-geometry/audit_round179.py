from pathlib import Path
from hashlib import sha1
from math import sin, cos, asin, sqrt, pi
from cmath import exp
from functools import lru_cache
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'japanesepolygon':'555445f976dcd2c49581fed5933f0dcb966875db','bankoff':'e6943459f146e6cc140df85421df59814fcc6f10','ponceletcircles':'9c0af955fbae9163bd2602cc247db784a8911d0a','poncelettriangle':'e88c85bb712e3781dcb84178d8e39c997121415a'}
counts={}; residual=0.; section='hash'; tol=2e-9

def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,e); counts[section]=counts.get(section,0)+1

def ok(v): ck(int(v),1)
def dot(a,b): return (a.conjugate()*b).real
def cross(a,b): return (a.conjugate()*b).imag
def polar(t,R=1): return R*exp(1j*pi*t/180)
def inc(T):
    A,B,C=T; a,b,c=abs(B-C),abs(C-A),abs(A-B); p=a+b+c
    return (a*A+b*B+c*C)/p,abs(cross(B-A,C-A))/p
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
@lru_cache(None)
def triang(i,j):
    if j-i<2:return ((),)
    return tuple(L+R+((i,k,j),) for k in range(i+1,j) for L in triang(i,k) for R in triang(k,j))
section='219'
T=[polar(t,1.7) for t in [15,80,150,220,295]]
fig=[((0,1,2),.208157781+1.108638446j,.475762098),((0,2,3),-.686663817+.029373085j,.711067654),((0,3,4),.387803252-.870235841j,.583028888),((1,2,3),-.939738845+.542558475j,.503682707),((1,3,4),-.154734266-.587808685j,.741334781),((1,4,0),1.003770327+.313025901j,.524841152)]
for ids,I,r in fig:
    U=[T[i] for i in ids];J,q=inc(U);ck(I,J);ck(r,q)
    for A,B in zip(U,U[1:]+U[:1]):ck(abs(cross(B-A,I-A))/abs(B-A),r)
ck(sum(x[2] for x in fig[:3]),sum(x[2] for x in fig[3:]))
for n in range(3,9):
    for seed in range(4):
        ang=[360*i/n+((i*13+seed*7)%9-4)*(2+seed) for i in range(n)];R=1+seed/3;U=[polar(t,R) for t in ang];gaps=[(ang[(i+1)%n]-ang[i])%360 for i in range(n)];target=R*(sum(cos(t*pi/360) for t in gaps)-(n-2));radii={ids:inc([U[i] for i in ids])[1] for ids in set(t for tr in triang(0,n-1) for t in tr)}
        for tr in triang(0,n-1):ck(len(tr),n-2);ck(sum(radii[t] for t in tr),target)
section='220'
for a in [.3,.5,1,2,3,7]:
    for b in [.2,.5,1,2,4,8]:
        R=a+b;rho=a*b*R/(a*a+a*b+b*b);t=a*b/R;A=-a+0j;B=b+0j;O=b-a+0j;x=rho*(a-b)/R;P=x+1j*sqrt((a+rho)**2-(x+a)**2);U=A+(P-A)*a/(a+rho);V=B+(P-B)*b/(b+rho);K=1j*t;L=-t+2j*sqrt(a*t);J=t+2j*sqrt(b*t)
        ck(abs(P-A),a+rho);ck(abs(P-B),b+rho);ck(abs(P-O),R-rho)
        for X in [0j,U,V]:ck(abs(X-K),t)
        ck(t*t,a*b*rho/(R+rho));ck(abs(U-P),rho);ck(abs(V-P),rho)
        for X,H,h in [(L,A,a),(J,B,b)]:ck(abs(X-H),h+t);ck(abs(X-O),R-t);ck(abs(X.real),t)
        if a==2 and b==1:
            ck(P,2/7+12j/7);ck(U,-2/5+6j/5);ck(V,8/13+12j/13);ck(L,-2/3+4j*sqrt(3)/3);ck(J,2/3+2j*sqrt(6)/3)

def step(A,O,I,R,r):
    v=I-A; u=v/abs(v)*exp(-1j*asin(r/abs(v)));B=A-2*dot(A-O,u)*u
    ck(abs(B-O),R);ck(cross(u,I-A),r);ok(0<dot(I-A,u)<abs(B-A));return B
section='221'
O=2+1.5j;I=1+1j;R=2.5;r=1
A=0j
for B in [4+0j,3j,0j]:A=step(A,O,I,R,r);ck(A,B)
for k in range(72):
    A=O+polar(5*k,R);B=step(A,O,I,R,r);C=step(B,O,I,R,r);D=step(C,O,I,R,r);ck(A,D);ok(abs(A-B)>0 and abs(B-C)>0 and abs(C-A)>0)
section='222'
for d in [0,.1,.35,.6,.85,.95]:
    R=1;O=0j;I=d+0j;r=(R*R-d*d)/(2*R);ok(d+r<R)
    for k in range(24):
        A=polar(15*k);B=step(A,O,I,R,r);C=step(B,O,I,R,r);J,q=inc([A,B,C]);ck(I,J);ck(r,q);u=(I-A)/abs(I-A);M=A-2*dot(A-O,u)*u;ck(abs(M-O),R);ck(abs(A-I)*abs(I-M),2*R*r);ck(abs(I-M),abs(B-M));ok(dot(I-A,M-I)>0)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
