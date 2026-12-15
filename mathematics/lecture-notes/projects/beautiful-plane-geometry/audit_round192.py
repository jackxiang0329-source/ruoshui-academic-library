from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import product
from math import sqrt, cos, sin, cosh, sinh, pi
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'hyperbolareflection':'1f0b9f64d4bdc25f141c0dc74f199d8421db4d76','confocalorthogonal':'3bdbb5a36ca6adfa60adbc5d010f188afc450863','ellipticcoordinates':'29ec2865c6e81aa94caeffe271469411852bd734','ivory':'30e808bfa9ad9d3ad8edf2ca1f2f5b156284ea0c'}
counts={};section='hash';residual=0.;tol=1e-9
def ok(v):
    assert v,section
    counts[section]=counts.get(section,0)+1
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b));assert e<=tol,(section,a,b,e)
    residual=max(residual,e);counts[section]=counts.get(section,0)+1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(t,a):return tuple(t*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sq(a):return dot(a,a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def unit(a):return mul(1/sqrt(sq(a)),a)
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='271'
for a,b,sign in product([.5,1,2,4],[.5,1,3],[-1,1]):
    c=sqrt(a*a+b*b);F1,F2=(sign*c,0),(-sign*c,0)
    for i in range(-16,17):
        t=i/8;X=(sign*a*cosh(t),b*sinh(t));r1=sqrt(sq(sub(X,F1)));r2=sqrt(sq(sub(X,F2)));u=unit(sub(X,F1));v=unit(sub(X,F2));n=sub(u,v);N=(X[0]/a**2,-X[1]/b**2);E=add(F2,mul(2*a,v));H=mul(.5,add(F1,E))
        ck(r2-r1,2*a);ok(sq(n)>0);ck(cross(unit(n),unit(N)));ck(sq(sub(E,F2)),4*a*a);ck(sq(sub(E,X)),r1*r1);ck(dot(unit(sub(X,H)),unit(sub(E,F1)))) if sq(sub(X,H))>1e-20 else ck(dot(sub(X,H),sub(E,F1)))
        for d,w in [(u,v),(v,u)]:
            R=sub(d,mul(2*dot(d,n)/sq(n),n));ck(R[0],w[0]);ck(R[1],w[1])
        for j in [-2,-1,0,1,2]:
            Y=(sign*a*cosh(j),b*sinh(j));ok(sq(sub(Y,E))+tol*max(1,sq(sub(Y,E)))>=sq(sub(Y,F1)))
X=(F(3),F(5,2));E=(F(9,13),F(20,13));H=(F(24,13),F(10,13));F1=(3,0);F2=(-3,0)
ok(X[0]**2/4-X[1]**2/5==1);ok(sq(sub(X,F1))==sq(sub(X,E))==F(25,4));ok(sq(sub(E,F2))==16);ok(H==mul(F(1,2),add(F1,E)));ok(dot(sub(X,H),sub(E,F1))==0);ok(cross(sub(X,F2),sub(E,F2))==0)
def coords(A,B,l,m):return ((A-l)*(A-m)/(A-B),(B-l)*(m-B)/(A-B))
params=[(B+d,B,B-h,B+d*r) for B,d,h,r in product(map(F,[1,4,9]),map(F,[1,5,8]),map(F,[1,3,7]),[F(1,5),F(1,2),F(4,5)])]
section='272'
for A,B,l,m in params:
    x2,y2=coords(A,B,l,m);ok(x2>0 and y2>0);ok(x2/(A-l)+y2/(B-l)==1);ok(x2/(A-m)+y2/(B-m)==1);ok(x2/((A-l)*(A-m))+y2/((B-l)*(B-m))==0)
    P=set()
    for i,j in product([-1,1],repeat=2):
        X=(i*sqrt(x2),j*sqrt(y2));P.add(X);c=sqrt(A-B);u=unit(sub(X,(-c,0)));v=unit(sub(X,(c,0)));n=(X[0]/float(A-l),X[1]/float(B-l));w=(X[0]/float(A-m),X[1]/float(B-m));ck(dot(unit(n),unit(w)));ck(dot(add(u,v),sub(u,v)));ck(cross(unit(n),unit(add(u,v))));ck(cross(unit(w),unit(sub(u,v))))
    ok(len(P)==4)
ok(coords(F(9),F(4),F(0),F(6))==(F(27,5),F(8,5)))
section='273'
for A,B,l,m in params:
    x2,y2=coords(A,B,l,m);ok(x2+y2==A+B-l-m);ok(l*m==A*B-B*x2-A*y2)
    for t in [l,m]:ok(t*t+(x2+y2-A-B)*t+A*B-B*x2-A*y2==0)
    gl=x2/(4*(A-l)**2)+y2/(4*(B-l)**2);gm=x2/(4*(A-m)**2)+y2/(4*(m-B)**2)
    ok(gl==(m-l)/(4*(A-l)*(B-l)));ok(gm==(m-l)/(4*(A-m)*(m-B)));ok(x2/(4*(A-l)*(A-m))-y2/(4*(B-l)*(m-B))==0)
    for i,j in product([-1,1],repeat=2):
        x,y=i*sqrt(x2),j*sqrt(y2);c=sqrt(A-B);r1=sqrt((x-c)**2+y*y);r2=sqrt((x+c)**2+y*y);ck(float(A)-(r1+r2)**2/4,float(l));ck(float(A)-(r1-r2)**2/4,float(m));L=(-x/(2*float(A-l)),-y/(2*float(B-l)));M=(-x/(2*float(A-m)),y/(2*float(m-B)));ck(cross(L,M)**2,float(gl*gm));ck(dot(L,M))
for A,B in [(F(9),F(4)),(F(16),F(9)),(F(5),F(1))]:
    for x2 in [F(0),(A-B)/2,A-B,2*(A-B)]:
        t=A-x2;ok((t not in (A,B))==(x2>0 and x2!=A-B))
        if t not in (A,B):ok(x2/(A-t)==1);ok((t<B)==(x2>A-B))
    for y2 in [F(1,4),F(1),F(4)]:
        t=B-y2;ok(t<B and y2/(B-t)==1)
for l,m in product(map(F,[-3,0,2]),map(F,[5,6,8])):
    x2,y2=coords(F(9),F(4),l,m);ok(x2<F('3.65')**2 and y2<F('2.75')**2)
section='274'
for B,d,h,k,r,s in product(map(F,[1,4,9]),map(F,[1,5,8]),map(F,[1,3]),map(F,[2,7]),[F(1,5),F(1,3)],[F(2,3),F(4,5)]):
    A=B+d;l1=B-h;l2=B-k;m1=B+r*d;m2=B+s*d
    R=[coords(A,B,l,m) for l,m in product([l1,l2],[m1,m2])];ok(R[0][0]*R[3][0]==R[1][0]*R[2][0]);ok(R[0][1]*R[3][1]==R[1][1]*R[2][1]);ok(sum(R[0])+sum(R[3])==sum(R[1])+sum(R[2]))
    P,Q,U,V=[tuple(map(sqrt,z)) for z in R];ck(sq(sub(P,V)),sq(sub(Q,U)))
    L=(sqrt((A-l2)/(A-l1)),sqrt((B-l2)/(B-l1)))
    for i,j in product([-1,1],repeat=2):
        Z=(i*Q[0],j*Q[1]);LP=(L[0]*P[0],L[1]*P[1]);LZ=(L[0]*Z[0],L[1]*Z[1]);ck(sq(sub(P,LZ)),sq(sub(Z,LP)))
for a,b,c,d in product(range(1,5),repeat=4):
    # Axis endpoint distance interchange is equivalent to equal squared-axis changes.
    ok((a*a+d*d==b*b+c*c)==(c*c-a*a==d*d-b*b))
ok([coords(F(9),F(4),F(l),F(m)) for l,m in product([-7,2],[5,8])]==[(F(64,5),F(11,5)),(F(16,5),F(44,5)),(F(28,5),F(2,5)),(F(7,5),F(8,5))])
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
