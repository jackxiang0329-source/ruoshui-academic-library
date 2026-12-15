from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import product
from math import sqrt, sin, cos, pi
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'joachimsthal':'8d8c238298db3d4abb7a913dbc887d889d6682d1','confocalcaustic':'f4b78d67bbe7757f10fa2ed4c3c3d6e39982a81e','billiardfour':'b52f7169debeb1c9c4907640ff3c3269df25afe3','focalchord':'286a3502514637e961bc6819f8d1c027549ba527'}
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
def mul(k,a):return tuple(k*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sq(a):return dot(a,a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def q(X,A,B):return (X[0]/A,X[1]/B)
def reflect(w,N):return sub(w,mul(2*dot(w,N)/sq(N),N))
def j2(X,w,A,B):return dot(w,q(X,A,B))**2/sq(w)
def next_state(X,w,A,B):
    t=-2*dot(w,q(X,A,B))/dot(w,q(w,A,B));Y=add(X,mul(t,w));return Y,reflect(w,q(Y,A,B)),t
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='275'
for a,b,k in product(map(F,[2,3,4]),map(F,[1,2]),map(F,[-2,-1,0,1,2])):
    A,B=a*a,b*b;X=(a*(1-k*k)/(1+k*k),b*2*k/(1+k*k));N=q(X,A,B)
    for slope in map(F,[-2,-1,0,1,2]):
        w=add(mul(-1,N),mul(slope,(-N[1],N[0])));J=j2(X,w,A,B);Y=X
        for _ in range(3):
            X0=Y;v=w;Y,w,t=next_state(X0,v,A,B);ok(t>0);ok(dot(Y,q(Y,A,B))==1);ok(dot(v,q(Y,A,B))==-dot(v,q(X0,A,B)));ok(dot(w,q(Y,A,B))==-dot(v,q(Y,A,B)));ok(sq(w)==sq(v));ok(j2(Y,w,A,B)==J);ok(J<=1/B);ok(J*B<=J/sq(q(Y,A,B)))
            # The homogeneous recurrence with z=1, using rational coordinates.
            d=B*X0[0]*v[0]+A*X0[1]*v[1];e=B*v[0]**2+A*v[1]**2;ok(Y==((e*X0[0]-2*d*v[0])/e,(e*X0[1]-2*d*v[1])/e));ok(J==d*d/(A*A*B*B*sq(v)))
Y=(F(16,5),F(9,5));ok(reflect((F(0),F(1)),q(Y,F(16),F(9)))==(-1,0));ok(j2(Y,(0,F(1)),F(16),F(9))==F(1,25));ok(q(Y,F(16),F(9))==(F(1,5),F(1,5)))
section='276'
for a,b,k,slope in product(map(F,[2,3,4]),map(F,[1,2]),map(F,[-2,-1,0,1,2]),map(F,[-3,-1,0,1,3])):
    A,B=a*a,b*b;X=(a*(1-k*k)/(1+k*k),b*2*k/(1+k*k));N=q(X,A,B);w=add(mul(-1,N),mul(slope,(-N[1],N[0])));n=(-w[1],w[0]);h=dot(n,X);eta=A*B*j2(X,w,A,B);ok(0<eta<=A);ok(eta<=A*B*sq(N));ok((eta==A*B*sq(N))==(slope==0));ok((A*n[0]**2+B*n[1]**2-h*h)/sq(n)==eta);ok((h*h-(A-B)*n[0]**2)/sq(n)==B-eta)
    S=(A-eta,B-eta)
    if eta not in (A,B):
        if h:
            T=(S[0]*n[0]/h,S[1]*n[1]/h);ok(dot(n,T)==h);ok(T[0]**2/S[0]+T[1]**2/S[1]==1)
        else:ok(S[0]*n[0]**2+S[1]*n[1]**2==0)
    if eta>B and A>B:ok(X[1]**2/B>=(eta-B)/(A-B))
    if eta==A and A>B:ok(X[0]==0 and w[0]==0)
    if eta==A==B:ok(h==0)
    Y,v,t=next_state(X,w,A,B);ok(A*B*j2(Y,v,A,B)==eta)
for X,w,eta,prod in [((F(16,5),F(9,5)),(F(-1),F(0)),F(144,25),F(81,25)),((F(12,5),F(12,5)),(F(0),F(-1)),F(256,25),F(-31,25))]:
    ok(144*j2(X,w,F(16),F(9))==eta);ok(9-eta==prod)
# Focal line and through-center hyperbolic asymptote cases.
ok(144*j2((F(4),F(0)),(F(-1),F(0)),F(16),F(9))==9)
X=(F(12,5),F(12,5));w=mul(-1,X);eta=144*j2(X,w,F(16),F(9));ok(9<eta<16);ok(cross(X,w)==0)
section='277'
for a,b in product([2.,3.,4.,5.],[1.,2.]):
    A,B=a*a,b*b;eta=A*B/(A+B);s1,s2=A/(A+B),B/(A+B)
    for i in range(72):
        t=i*pi/36;n=(cos(t),sin(t));v=(-n[1],n[0]);h=sqrt(s1*n[0]**2+s2*n[1]**2);L=sqrt(1-h*h);P=sub(mul(h,n),mul(L,v));R=add(mul(h,n),mul(L,v));ck(sq(P),1);ck(sq(R),1);ck(dot(sub(P,R),add(P,R)));ok(cross(P,R)>0)
        W=[(a*p[0],b*p[1]) for p in [P,R,mul(-1,P),mul(-1,R)]];X=W[0];w=sub(W[1],X);v0=w
        for j in range(4):
            ck(A*B*j2(X,w,A,B),eta);Y,z,t=next_state(X,w,A,B);T=W[(j+1)%4];ck(Y[0],T[0]);ck(Y[1],T[1]);ok(t>0);target=sub(W[(j+2)%4],T);ck(cross(z,target)/sqrt(sq(z)*sq(target)));ok(dot(z,target)>0);X,w=Y,z
        ck(X[0],W[0][0]);ck(X[1],W[0][1]);ck(cross(v0,w)/sqrt(sq(v0)*sq(w)));ok(dot(v0,w)>0);ok(min(sq(sub(W[0],y)) for y in W[1:])>0)
ok(F(16)*F(9)/(16+9)==F(144,25));ok(F(288,625)+F(337,625)==1);ok(F(16,25)*F(9,25)+F(9,25)*F(16,25)==F(288,625))
section='278'
for e,D,c in product([F(1,5),F(1,2),F(4,5),F(1)],map(F,[1,2,3,5]),[F(-1),F(-4,5),F(-3,5),F(0),F(3,5),F(4,5),F(1)]):
    p=e*D
    if e==1 and abs(c)==1:ok(1-e*e*c*c==0);continue
    r=p/(1+e*c);s=p/(1-e*c);ok(r>0 and s>0);ok(r==e*(D-r*c));ok(s==e*(D+s*c));ok(1/r+1/s==2/p);ok(r+s==2*p/(1-e*e*c*c));ok(r+s>=2*p);ok((r+s==2*p)==(c==0))
    if e<1:ok(r+s<=2*p/(1-e*e));ok((r+s==2*p/(1-e*e))==(abs(c)==1))
    # Squared focus-directrix relation in coordinates with F at the origin.
    for R,d in [(r,c),(-s,c)]:ok(R*R==e*e*(D-R*d)**2)
ok(F(5,6)+F(1,2)==F(4,3));ok(F(1,5)+F(4,5)==1)
ok(F(8,5)**2/4+(F(3,5)**2*3)/3==1);ok(F(3,5)**2+F(3,5)**2*3==F(36,25));ok(F(4)**2==4*4);ok(F(-1)**2==4*F(1,4));ok(F(3)**2+F(4)**2==25)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
