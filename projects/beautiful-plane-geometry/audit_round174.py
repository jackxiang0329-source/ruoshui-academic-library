from pathlib import Path
from hashlib import sha1
from math import sqrt, dist, sin, cos, pi, atan2
import sys, json
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected = {'isodynamicaxis':'ef32aca5bd8053fbb3464e05628f2a7f490d2ec8','isodynamicexist':'3b32232b7d94995b5a6ab3f6288b66ade9109ebf','isodynamicinverse':'9566ab62b2d86dc639ed9d097777f4ce879ff6b2','isodynamicpedal':'09e29ad6a3e9e62fc1b9f99d4d80f47dd89989fd','parameshvara':'b1330b2d90308f5b972041f83b55932e2d28ca2c'}
counts={}; maxerr=0.; name='hash'
def check(a,b):
    global maxerr
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<1e-9,(name,a,b,e)
    maxerr=max(maxerr,e); counts[name]=counts.get(name,0)+1
def ok(x): check(int(x),1)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,t): return tuple(x*t for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def foot(p,a,b):
    v=sub(b,a); return add(a,mul(v,dot(sub(p,a),v)/dot(v,v)))
def polar(t,r=1): return (r*cos(t*pi/180),r*sin(t*pi/180))
def point(a,b):
    for x,y in zip(a,b): check(x,y)
def sides(T):
    A,B,C=T; return dist(B,C),dist(C,A),dist(A,B)
def weighted(T,P):
    w=[s*dist(v,P) for s,v in zip(sides(T),T)]; check(w[0],w[1]);check(w[1],w[2]);ok(min(w)>0)
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes(); ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
T=((0,1),(-1,0),(3,0)); O=(1,-1); R=sqrt(5); K=(-1/7,4/7)
P=((-19+16*sqrt(3))/37,(40-22*sqrt(3))/37); Q=((-19-16*sqrt(3))/37,(40+22*sqrt(3))/37)
name='196'
for X in [P,Q]:
    weighted(T,X);check(dist(X,(-2,0)),sqrt(5));check(dist(X,(-3/7,8/7)),4*sqrt(5)/7)
ok(dist(P,Q)>0)
name='197'
for X in T: check(dist(X,O),R)
S=add(O,mul(sub(P,O),R/dist(P,O)));check(dist(S,O),R);check(dist(P,O)*dist(Q,O),R*R);point(Q,add(O,mul(sub(P,O),R*R/dist(P,O)**2)));ok(dist(P,O)<R<dist(Q,O))
for X in T: check(dist(Q,X)/dist(P,X),R/dist(P,O))
name='198'
U=((0,3),(0,0),(4,0)); V=((-414+384*sqrt(3))/193,(-48+162*sqrt(3))/193);weighted(U,V)
def pedal(T,P,R):
    A,B,C=T; D,E,F=foot(P,B,C),foot(P,C,A),foot(P,A,B)
    for f,u,v in [(D,B,C),(E,C,A),(F,A,B)]:check(dot(sub(P,f),sub(v,u)),0)
    for u,v,s,x in [(E,F,sides(T)[0],A),(F,D,sides(T)[1],B),(D,E,sides(T)[2],C)]:check(dist(u,v),s*dist(P,x)/(2*R))
    check(dist(D,E),dist(E,F));check(dist(E,F),dist(F,D));ok(dist(D,E)>0)
pedal(U,V,2.5)
name='199'
def axis(T,O,R,K,P,Q):
    a,b,c=sides(T); w=[a*a,b*b,c*c]; total=sum(w)
    point(K,tuple(sum(t[i]*v for t,v in zip(T,w))/total for i in range(2)))
    k=dist(K,O);p=dist(P,O);q=dist(Q,O);ok(0<p<k<R<q)
    check(cross(sub(P,O),sub(K,O)),0);check(cross(sub(Q,O),sub(K,O)),0)
    check(p,k/(1+sqrt(1-k*k/(R*R))));check(p*q,R*R)
    for X in [P,Q]:weighted(T,X)
axis(T,O,R,K,P,Q)
for b in [35,65,95,145,175]:
    for c in [190,220,250,290,325]:
        T=(polar(0),polar(b),polar(c));w=[v*v for v in sides(T)];K=tuple(sum(v*t[i] for v,t in zip(w,T))/sum(w) for i in range(2)); k=dist(K,(0,0));p=k/(1+sqrt(1-k*k));q=1/p;P=mul(K,p/k);Q=mul(K,q/k)
        axis(T,(0,0),1,K,P,Q);pedal(T,P,1);pedal(T,Q,1)
name='200'
def quad(T,R):
    A,B,C,D=T;a,b,c,d=dist(A,B),dist(B,C),dist(C,D),dist(D,A);s=(a+b+c+d)/2;e=dist(A,C)
    area=abs(sum(cross(T[i],T[(i+1)%4]) for i in range(4)))/2
    den=(s-a)*(s-b)*(s-c)*(s-d);ok(den>0);check(area*area,den)
    check(R,.25*sqrt((a*b+c*d)*(a*c+b*d)*(a*d+b*c)/den));check(4*R*area,(a*b+c*d)*e);check(e*e,(a*c+b*d)*(a*d+b*c)/(a*b+c*d));ok(R+1e-10>=s/(2*sqrt(2)))
quad(tuple(polar(t,2) for t in [137,220,319,413]),2)
for b in [15,45,90,120]:
    for c in [135,160,180,230]:
        for d in [250,270,315,350]:quad(tuple(polar(t) for t in [0,b,c,d]),1)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':maxerr,'tolerance':1e-9}))
