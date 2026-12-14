from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from math import sqrt
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'shooting':'93576864287f52a07ae1ab120ad02669646ce596','sawayama':'cac49662cb4c6fe6fb3f67580fef59435c4d7c2c','sawayamathebault':'caf38f8acffd195c7d59df546d21bb01fecc1a33','verrier':'9d3188f95cfd2547fef5f527c940f28c9e291ee8'}
counts={}; residual=0.; section='hash'; tol=1e-9
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,float(e)); counts[section]=counts.get(section,0)+1
def ok(v): ck(int(v),1)
def exact(a,b):
    assert a==b,(section,a,b); counts[section]=counts.get(section,0)+1
def sq(p):return sum(x*x for x in p)
def sub(p,q):return tuple(x-y for x,y in zip(p,q))
def dot(a,b):return (a.conjugate()*b).real
def cross(a,b):return (a.conjugate()*b).imag
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='231'
for b in [F(1,5),F(1,3),F(1,2),F(2,3),F(4,5)]:
    for f in [F(-3,4),F(-1,2),F(0),F(1,2),F(3,4),F(4,5)]:
        k=(1-b)*f;rho=(1-b*b-k*k)/(2*b);R=1/(2*b);O=(F(0),R);P=(k,b+rho);K=(k,b);T=tuple(x/sq(K) for x in K)
        ok(0<rho<R);exact(sq(P),1+rho*rho);exact(sq(sub(P,O)),(R-rho)**2);exact(sq(sub(K,P)),rho*rho);exact(sq(sub(T,P)),rho*rho);exact(sq(sub(T,O)),R*R);exact(sq(K)*sq(T),1);exact(K[0]*T[1],K[1]*T[0]);exact(sum(x*y for x,y in zip(K,T)),1)
# plotted instance: k=2/5, b=1/2
K=(F(2,5),F(1,2));P=(F(2,5),F(109,100));T=tuple(x/sq(K) for x in K)
exact(T,(F(40,41),F(50,41)));exact(sq(sub(P,T)),F(59,100)**2);exact(sq(sub(T,(0,1))),1)
def setup(A,C):
    O=complex(C/2,(abs(A)**2-C*A.real)/(2*A.imag));R=abs(O);a,b,c=abs(A-C),C,abs(A);s=a+b+c
    I=(b*A+c*C)/s;r=I.imag
    return O,R,I,r
def tangent(A,D,h,O,R):
    v=(A-D)/abs(A-D);e=(v+h)/abs(v+h);p=e.imag
    b=R*p-dot(O-D,e);c=abs(O-D)**2-R*R
    # endpoint D is on the circumcircle, so c=0 there.
    t=(-b+sqrt(max(0,b*b-(1-p*p)*c)))/(1-p*p);P=D+t*e;rho=t*p;K=complex(P.real,0);E=D+dot(P-D,v)*v
    return P,rho,K,E
def check_circle(A,D,h,O,R,I,P,rho,K,E):
    ok(0<rho<R);ck(abs(P-O)+rho,R);ck(abs(P-K),rho);ck(abs(P-E),rho);ck(dot(P-E,A-D));ck(cross(I-K,E-K));ok(dot(K-D,h)>0);ok(dot(E-D,A-D)>0);ok(abs(E-K)>0)
tri=[complex(x,y) for x in [-1,0,1,2,3,5] for y in [.7,1.5,3,5]]
section='232'
for A in tri:
    O,R,I,r=setup(A,4)
    for d in [.2,1,2,3,3.8]:
        for h in [1,-1]:
            P,rho,K,E=tangent(A,d,h,O,R);check_circle(A,d,h,O,R,I,P,rho,K,E)
# exact plotted formulas rechecked against independent angle-bisector construction
O,R,I,r=setup(3j,4);P,rho,K,E=tangent(3j,2,1,O,R)
c=(sqrt(13)-2)/3;rp=4/(1+sqrt(1+4*c*c));ck(P,complex(2+c*rp,rp));ck(rho,rp);ok(dot(I-E,K-E)<0)
section='233'
for A in tri:
    O,R,I,r=setup(A,4)
    for d in [.2,1,2,3,3.8]:
        P,rho,K,E=tangent(A,d,1,O,R);Q,sigma,J,Ft=tangent(A,d,-1,O,R)
        v=(A-d)/abs(A-d);w=(1+v.real)/2
        ck(dot(P-d,Q-d));ck(I,w*P+(1-w)*Q);ck(r,w*rho+(1-w)*sigma);ck(cross(I-P,Q-P));ok(0<w<1);ok(dot(I-P,Q-P)>0);ok(dot(I-Q,P-Q)>0)
Q,sigma,J,Ft=tangent(3j,2,-1,2+1.5j,2.5);c=(sqrt(13)+2)/3;rq=4/(1+sqrt(1+4*c*c));ck(Q,complex(2-c*rq,rq));ck(sigma,rq)
section='234'
for A in tri:
    O,R,I,r=setup(A,4);U,rho,K,E=tangent(A,0,1,O,R);check_circle(A,0,1,O,R,I,U,rho,K,E)
# Integer-coordinate right triangle example, exact squared distances.
O=(F(2),F(3,2));U=(F(2),F(2));I=(F(1),F(1));E=(F(0),F(2));K=(F(2),F(0));T=(F(2),F(4))
exact(sq(sub(U,O)),F(1,4));exact(sq(sub(E,U)),4);exact(sq(sub(K,U)),4);exact(sq(sub(T,O)),F(25,4));exact(sq(sub(T,U)),4);exact(tuple((a+b)/2 for a,b in zip(E,K)),I)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
