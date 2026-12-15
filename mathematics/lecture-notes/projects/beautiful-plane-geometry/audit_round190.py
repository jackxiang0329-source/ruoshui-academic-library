from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import product
from math import acos, sin, cos, pi
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'jacobiconcurrent':'22359a53e1979e1f24c01cfb3e24d2266da93568','kariya':'d70ed4697abd3ce05283ddaa044d422a05e2355e','marionwalter':'3d5f5db8f0e0258c399b97c53fecb461bb06e378','vanaubelcevian':'315121b69e8253c17e3b2406cb184d9434deb2ee'}
counts={}; section='hash'; residual=0.; tol=1e-9
def ok(v):
    assert v,section
    counts[section]=counts.get(section,0)+1
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b));ok(e<=tol);residual=max(residual,e)
def dot(a,b):return (a.conjugate()*b).real
def cross(a,b):return (a.conjugate()*b).imag
def norm(v):return tuple(F(x)/sum(v) for x in v)
def det(a,b,c):return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='263'
for A in [complex(x,y) for x in [-2,0,1,2,5] for y in [.5,1,3,5]]:
    V=[A,0j,4+0j];L=[abs(V[(i+1)%3]-V[(i+2)%3]) for i in range(3)];angles=[]
    for i,a in enumerate(V):
        b,c=V[(i+1)%3],V[(i+2)%3];angles.append(acos(dot(b-a,c-a)/abs(b-a)/abs(c-a)))
    for f in product([.15,.35,.6],repeat=3):
        th=[min(pi/4,(pi-a)*k) for a,k in zip(angles,f)];w=[l*sin(t)/sin(a+t) for l,t,a in zip(L,th,angles)];P=sum(a*k for a,k in zip(V,w))/sum(w);ok(min(w)>0)
        for i,a in enumerate(V):
            j,k=(i+1)%3,(i+2)%3;b,c=V[j],V[k];d=b+(c-b)*complex(cos(th[j]),-sin(th[j]))*sin(th[k])/sin(th[j]+th[k]);ok(cross(c-b,d-b)<0);ck(cross(d-a,P-a)/abs(d-a)/abs(P-a));ck(dot(c-b,d-b)/abs(c-b)/abs(d-b),cos(th[j]));ck(dot(b-c,d-c)/abs(b-c)/abs(d-c),cos(th[k]))
A,B,C=3j,0j,4+0j;P=complex(6/7,6/7)
for a,d in [(A,2-2j),(B,3.5+3.5j),(C,-1.5+1.5j)]:ck(cross(d-a,P-a))
section='264'
for x,y,z in product(range(1,7),repeat=3):
    a,b,c=y+z,z+x,x+y;s=x+y+z;I=norm((a,b,c));D=norm((0,z,y));E=norm((z,0,x));G=norm((y,x,0))
    for t in [F(k,8) for k in range(9)]:
        u=(1-t)*F(a*b,2*s)+t*z;v=(1-t)*F(a*c,2*s)+t*y;w=(1-t)*F(b*c,2*s)+t*x;P=norm((u*v,u*w,v*w));ok(min(P)>0)
        for i,Q in enumerate([D,E,G]):
            R=tuple((1-t)*r+t*q for r,q in zip(I,Q));j,k=(i+1)%3,(i+2)%3;ok(P[j]*R[k]==P[k]*R[j])
        if t==0:ok(P==I)
        if t==1:ok(P==norm((y*z,x*z,x*y)))
for a,d in [(3j,1+.5j),(0j,1.3+1.4j),(4+0j,.5+1j)]:ck(cross(d-a,complex(26/31,28/31)-a))
section='265'
for l in [1+F(i,j) for i in range(1,31) for j in range(1,16)]:
    P=[norm(v) for v in [(l,1,1),(l,l,1),(1,l,1),(1,l,l),(1,1,l),(l,1,l)]];G=norm((1,1,1));A=[abs(det(G,a,b)) for a,b in zip(P,P[1:]+P[:1])];ok(len(set(P))==6);ok(all(max(v)==l*min(v) for v in P));ok(len(set(A))==1);ok(sum(A)==2*(l-1)**2/((l+2)*(2*l+1)))
    if l==2:ok(sum(A)==F(1,10))
P=[norm(v) for v in [(2,1,1),(2,2,1),(1,2,1),(1,2,2),(1,1,2),(2,1,2)]]
ok([(a+4*c,3*a) for a,b,c in P]==[(F(3,2),F(3,2)),(F(6,5),F(6,5)),(F(5,4),F(3,4)),(F(9,5),F(3,5)),(F(9,4),F(3,4)),(F(2),F(6,5))])
section='266'
for x,y,z in product(range(1,13),repeat=3):
    A,B,C=(1,0,0),(0,1,0),(0,0,1);P=norm((x,y,z));D=norm((0,y,z));E=norm((x,0,z));G=norm((x,y,0));ok(F(y+z,x)==F(z,x)+F(y,x));ok(abs(det(A,B,P))/abs(det(B,C,P))==F(z,x));ok(abs(det(A,C,P))/abs(det(B,C,P))==F(y,x));ok(abs(det(A,B,P))/abs(det(D,B,P))==F(y+z,x));ok(abs(det(A,C,P))/abs(det(D,C,P))==F(y+z,x));ok(abs(det(D,B,P))+abs(det(D,C,P))==abs(det(B,C,P)))
    for a,d in [(A,D),(B,E),(C,G)]:ok(det(a,d,P)==0)
ok(norm((2,3,4))==(F(2,9),F(1,3),F(4,9)));ok(F(7,2)==2+F(3,2))
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
