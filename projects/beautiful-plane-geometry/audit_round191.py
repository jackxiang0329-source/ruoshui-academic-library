from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import product
from math import sqrt, sin, cos, pi
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'carnotperpendicular':'ae1ee00acf2f4f209887866fba9a1df2d0d3f903','conicdiameter':'2e384806b1410dfdabbee0f070597dbbea74704a','hyperbolaasymptotetangent':'eb74a44d7a5bd8bb7bd0d4a3b3507d24eca04ac2','ellipsereflection':'4c0c86bb7a776e974b150825788649322208c2a4'}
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
def foot(P,A,B):
    v=sub(B,A);return add(A,mul(F(dot(sub(P,A),v),sq(v)),v))
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='267'
for ax,ay in product(range(-2,3),range(1,5)):
    A,B,C=(ax,ay),(0,0),(4,0);edges=[(B,C),(C,A),(A,B)]
    for P in product(range(-3,8),repeat=2):
        D,E,G=[foot(P,a,b) for a,b in edges];T=[sq(sub(a,d))-sq(sub(b,d)) for (a,b),d in zip(edges,[D,E,G])];ok(sum(T)==0)
        for (a,b),d,t in zip(edges,[D,E,G],T):ok(dot(sub(P,d),sub(b,a))==0);ok(t==sq(sub(P,a))-sq(sub(P,b)))
        v=sub(B,A)
        for h in [F(-2),F(-1,3),F(0),F(1,2),F(3)]:
            H=add(G,mul(h,v));R=T[0]+T[1]+sq(sub(A,H))-sq(sub(B,H));ok(R==2*h*sq(v));ok((R==0)==(H==G));ok(sub(H,mul(R/(2*sq(v)),v))==G)
A,B,C=(0,3),(0,0),(4,0);P=(5,4);D,E,G=[foot(P,a,b) for a,b in [(B,C),(C,A),(A,B)]];ok((D,E,G)==((5,0),(F(68,25),F(24,25)),(0,4)));ok([sq(sub(a,d))-sq(sub(b,d)) for (a,b),d in zip([(B,C),(C,A),(A,B)],[D,E,G])]==[24,-9,-15])
section='268'
for a,b,p,q in product([F(1),F(2),F(3)],[F(1),F(2)],range(-3,4),range(-3,4)):
    if not(p or q):continue
    for sgn in [1,-1]:
        eta=p*p/a**2+sgn*q*q/b**2;w=(a*a*q,-sgn*b*b*p);ok(p*w[0]/a**2+sgn*q*w[1]/b**2==0)
        if not eta:continue
        for s in [F(-2),F(-1),F(-1,4),F(0),F(1,4),F(1),F(2)]:
            m=mul(s,w);Fm=m[0]**2/a**2+sgn*m[1]**2/b**2-1;T=-Fm/eta
            if sgn==1:ok((T>0)==(Fm<0))
            else:ok(T==a*a*b*b*s*s+1/eta);ok((T>0)==(eta>0 or a*a*b*b*s*s>-1/eta))
            if T>0:
                for sign in [-1,1]:
                    x,y=add(m,mul(sign*sqrt(T),(p,q)));ck(x*x/float(a*a)+sgn*y*y/float(b*b),1)
for a,p,q in product([F(1,2),F(1),F(3)],range(-3,4),range(-3,4)):
    if not q:continue
    y=2*a*p/q
    for h in [F(-1),F(0),F(1,3),F(2)]:
        x=a*p*p/(q*q)+h;T=(4*a*x-y*y)/(q*q);ok((T>0)==(h>0))
        if T>0:
            for sign in [-1,1]:
                X,Y=add((x,y),mul(sign*sqrt(T),(p,q)));ck(Y*Y,4*float(a)*X)
# Zero quadratic coefficient: linear, empty, entire line (degenerate conic).
for y in range(-4,5):
    for x in range(-4,5):
        for t in [-3,0,2]:ok((x+t)**2-(y+t)**2-1==x*x-y*y-1+2*t*(x-y));ok(y*y-4*(x+t)==y*y-4*x-4*t)
for x in [F(-3),F(-12,5),F(-2),F(2),F(12,5),F(3)]:ok((x*x/4-1>0)==(abs(x)>2))
section='269'
for k,m,n in product([F(-3),F(-1),F(1,2),F(1),F(3)],range(-6,7),range(-6,7)):
    if not m or not n:continue
    T=F(m*n);D=1-4*k/T;ok((D==0)==(T==4*k));ok((F(m,2)*F(n,2)==k)==(D==0));ok((D>0)==(T*k<0 or abs(T)>4*abs(k)))
    if D>=0:
        for u in [(1-sqrt(D))/2,(1+sqrt(D))/2]:
            ck(m*u*n*(1-u),float(k));ok((0<u<1)==(T*k>0))
for a,b,u in product([F(1,2),F(1),F(3)],[F(1),F(2),F(5)],[F(-3),F(-1),F(1,3),F(1),F(2)]):
    v=1/u;X=(a*(u+v)/2,b*(u-v)/2);A=(a*u,b*u);B=(a*v,-b*v);ok(X==mul(F(1,2),add(A,B)));ok(abs(cross(A,B))/2==a*b);ok(X[0]**2/a**2-X[1]**2/b**2==1)
ok(F(2)*(-2)==-4);ck((1+sqrt(2))*(-1+sqrt(2)),1);ck((1-sqrt(2))*(-1-sqrt(2)),1)
section='270'
for a,b in [(2,1),(2.5,1.5),(3,2),(5,1),(5,4)]:
    c=sqrt(a*a-b*b);F1,F2=(-c,0),(c,0)
    for i in range(72):
        t=i*pi/36;X=(a*cos(t),b*sin(t));d1=sqrt(sq(sub(X,F1)));d2=sqrt(sq(sub(X,F2)));u=mul(1/d1,sub(X,F1));v=mul(1/d2,sub(X,F2));n=add(u,v);E=add(X,mul(d1,v));H=mul(.5,add(F1,E));ck(d1+d2,2*a);ck(sq(sub(E,F2)),4*a*a);ck(sq(sub(E,X)),d1*d1);ck(dot(sub(X,H),sub(E,F1)));N=(X[0]/a**2,X[1]/b**2);ck(cross(n,N));r=sub(u,mul(2*dot(u,n)/sq(n),n));ck(r[0],-v[0]);ck(r[1],-v[1])
        for j in range(12):
            Y=(a*cos(j*pi/6),b*sin(j*pi/6));ok(sq(sub(Y,E))+tol>=sq(sub(Y,F1)))
X=(F(3,2),F(6,5));E=(F(1,13),F(60,13));H=(F(-25,26),F(30,13));F1=(-2,0);F2=(2,0);ok(sq(sub(X,E))==sq(sub(X,F1))==F(1369,100));ok(sq(sub(E,F2))==25);ok(H==mul(F(1,2),add(F1,E)));ok(dot(sub(X,H),sub(E,F1))==0)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':tol}))
