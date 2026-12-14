from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from math import sin, cos, sqrt, radians
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'parallelstripcircle':'7e3e1066afe63aaf48f4d53b85e88c9d4f7f1aa6','anglecirclequadratic':'4b63de3b24d3309fc215502700b12d194a363518','anglecirclechain':'607e201196c5cda8f8c3b3349c056cf4900de219','linetangenttriple':'cd630e2372e3d4736b918f7deff15758ded73b92'}
counts={}; residual=0.; section='hash'; tol=1e-9

def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,float(e)); counts[section]=counts.get(section,0)+1

def ok(v): ck(int(v),1)
def exact(a,b):
    assert a==b,(section,a,b); counts[section]=counts.get(section,0)+1
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='227'
for r in [.2,.9,1,2,4]:
    for s in [.1,.5,1,3]:
        for u in [-2,0,1.5]:
            for f in [-1.2,-1,-.75,0,.5,1,1.2]:
                v=(r+s)*f;O=complex(u,v);gap=(r+s)**2-v*v
                xs=[] if gap<0 else [u] if gap==0 else [u-sqrt(gap),u+sqrt(gap)]
                exact(len(xs),2 if abs(f)<1 else 1 if abs(f)==1 else 0)
                for x in xs:
                    X=complex(x,0);L=X+r*(O-X)/(r+s)
                    ck(abs(X-O),r+s);ck(abs(L-X),r);ck(abs(L-O),s);ck(abs(X.imag-r),r);ck(abs(X.imag+r),r)
O=1.3j;r=.9;s=sqrt(3.13)-r
for X in [-1.2+0j,1.2+0j]:ck(abs(X-O),r+s)
section='228'
for R in [1,3,5]:
    for alpha in [5,15,30,45,60,80]:
        p=sin(radians(alpha));q=cos(radians(alpha))
        for h in [-.9,-.4,0,.3,.8]:
            for k in [-.3,0,.3]:
                O=R*complex(h,k);c=abs(O)**2-R*R;b=R*p-O.real;t=-c/(b+sqrt(b*b-q*q*c));rho=t*p
                ok(c<0);ok(t>0 and 0<rho<R);ck(q*q*t*t+2*b*t+c);ck(abs(t-O)+rho,R)
                for z in [complex(q,p),complex(q,-p)]:
                    E=t*q*z;ck(abs(t-E),rho);ck(((t-E).conjugate()*z).real);ok(t*q>0)
                neg=(-b-sqrt(b*b-q*q*c))/(q*q);ok(neg<0)
ck(8/3*.5,4/3);ck(abs(8/3-1)+4/3,3)
section='229'
for p in [.05,.1,.2,1/3,.5,.7,.9]:
    q=sqrt(1-p*p);ratio=(1+p)/(1-p)
    for t in [.1,1,1.5,3]:
        ts=[t*ratio**i for i in range(5)];rs=[p*x for x in ts]
        for i in range(5):
            ck(abs(ts[i]-ts[i]*q*complex(q,p)),rs[i]);ok(ts[i]*q>0)
            for j in range(i+1,5):
                if j==i+1:ck(ts[j]-ts[i],rs[j]+rs[i]);ck(rs[j]/rs[i],ratio)
                else:ok(ts[j]-ts[i]>rs[j]+rs[i])
for a,b in [(F(3,2),F(3)),(F(3),F(6))]:exact(b-a,(a+b)/3)
section='230'
for a in [F(1,5),F(1,2),F(1),F(3,2),F(2),F(5)]:
    for b in [F(1,4),F(1,2),F(1),F(3,2),F(3),F(7)]:
        R,S=a*a,b*b;c=a*b/(a+b);r=c*c;x=2*a*c;z=2*a*b
        exact(1/c,1/a+1/b);exact(z-x,2*b*c);ok(0<x<z);ok(0<r<min(R,S))
        for u,v,A,B in [(0,x,R,r),(x,z,r,S),(0,z,R,S)]:exact((u-v)**2+(A-B)**2,(A+B)**2)
exact((F(1)*F(3,2)/(F(1)+F(3,2)))**2,F(9,25))
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
