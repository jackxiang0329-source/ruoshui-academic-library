from pathlib import Path
from hashlib import sha1
from fractions import Fraction as F
from itertools import combinations
from math import pi, sqrt
from cmath import exp
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'centroidincenter': '56a9bc09b969e73eda11b8ee52b7a1fd1b49047d', 'miquelfiveline': '6e11da23e8a5f16571832c5f401c48f28153b52f', 'newtontangential': '87025de5198ae78f945d23b3cf5658247e8eb031', 'ptolemysecond': '8dd96c62aa2379960c4f69c1df581275d1079309'}
counts={}; residual=0.; section='hash'
def ck(a,b=0,tol=1e-9):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(section,a,b,e)
    residual=max(residual,float(e)); counts[section]=counts.get(section,0)+1
def ok(a): ck(int(a),1)
def exact(a,b=0):
    assert a==b,(section,a,b); counts[section]=counts.get(section,0)+1
def cross(a,b): return (a.conjugate()*b).imag
def dot(a,b): return (a.conjugate()*b).real
def polar(t): return exp(1j*pi*t/180)
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='215'
for A,B,C in [(3j,0j,4+0j),(0j,2+0j,1+sqrt(3)*1j)]+[(0j,4+0j,x+y*1j) for x in [-2,0,1,2,3,5] for y in [.5,1.5,3,5]]:
    a,b,c=abs(B-C),abs(C-A),abs(A-B);s=(a+b+c)/2;D=abs(cross(B-A,C-A))/2;R=a*b*c/(4*D);r=D/s;G=(A+B+C)/3;I=(a*A+b*B+c*C)/(2*s)
    ck(abs(G-I)**2,2*(a*a+b*b+c*c)/9-(a**3+b**3+c**3)/(6*s)-2*R*r);ck(9*abs(G-I)**2,s*s+5*r*r-16*R*r)
    for P,Q in [(A,B),(B,C),(C,A)]:ck(abs(cross(Q-P,I-P))/abs(Q-P),r)
    if A==3j:ck(G,4/3+1j);ck(I,1+1j);ck(abs(G-I),1/3)
section='216'
def intersect(L,K):
    a,b,c=L;d,e,f=K;det=a*e-b*d;assert det;return ((c*e-b*f)/det,(a*f-c*d)/det)
def norm2(P):return sum(t*t for t in P)
def circle(P,Q,S):
    U=tuple(q-p for p,q in zip(P,Q));V=tuple(s-p for p,s in zip(P,S));a,b=intersect((*U,norm2(P)-norm2(Q)),(*V,norm2(P)-norm2(S)));return a,b,-norm2(P)-a*P[0]-b*P[1]
def value(C,P):return norm2(P)+C[0]*P[0]+C[1]*P[1]+C[2]
L=[(F(2),F(-1),F(5,4)),(F(1),F(1),F(1,2)),(F(4),F(5),F(-5,2)),(F(1),F(0),F(5,12)),(F(1),F(-2),F(-5,6))]
P={ij:intersect(L[ij[0]],L[ij[1]]) for ij in combinations(range(5),2)};exact(len(set(P.values())),10)
C={ijk:circle(*(P[ij] for ij in combinations(ijk,2))) for ijk in combinations(range(5),3)}
M=[(F(285970,569211),F(659075,1138422)),(F(125315,186096),F(-120115,186096)),(F(8215,33756),F(2735,33756)),(F(28583215,22410106),F(7622305,11205053)),(F(24025,61356),F(-8665,20452))]
for i,m in enumerate(M):
    for ijk in combinations([j for j in range(5) if j!=i],3):exact(value(C[ijk],m))
exact(len(set(M)),5)
for ijk in combinations(range(5),3):
    a,b,c=[M[i] for i in ijk];ok((b[0]-a[0])*(c[1]-a[1])!=(b[1]-a[1])*(c[0]-a[0]))
for fixed in [3,4]:
    others=[j for j in range(5) if j!=fixed];points=[P[tuple(sorted((fixed,j)))] for j in others]+[M[j] for j in others];exact(len(set(points)),8)
K=circle(*M[:3]);exact(K,(F(-228055,117696),F(-1565,39232),F(96275,235392)))
for m in M:exact(value(K,m))
for m,q in zip(M,[(.502397178,.578937336),(.673389004,-.645446436),(.243364143,.081022633),(1.275460946,.680256042),(.391567247,-.423674946)]):
    for a,b in zip(m,q):ck(float(a),b)
ck(float(-K[0]/2),.968830717);ck(float(-K[1]/2),.019945452);ck(sqrt(float((K[0]**2+K[1]**2)/4-K[2])),.728033084)
section='217'
for A,B,C,D in [(.5+1j,-1+1j,-1-2j,1.4-.2j)]+[tuple((2*n*m/(n+m)) for n,m in zip(U,U[1:]+U[:1])) for U in [tuple(polar(t) for t in [0,b,c,d]) for b in [50,80,110] for c in [160,190,220] for d in [260,290,320]]]:
    T=(A,B,C,D);M=(A+C)/2;N=(B+D)/2
    for j in range(4):
        X,Y=T[j],T[(j+1)%4];ck(abs(cross(Y-X,-X))/abs(Y-X),1)
    ck(cross(M,N));ck(abs(A-B)+abs(C-D),abs(B-C)+abs(D-A))
section='218'
for A,B,C,D in [tuple(2.5*polar(t) for t in [125,205,320,405])]+[tuple(polar(t) for t in [0,b,c,d]) for b in [25,60,90] for c in [125,180,210] for d in [235,270,330]]:
    a,b,c,d=abs(A-B),abs(B-C),abs(C-D),abs(D-A);e,f=abs(A-C),abs(B-D);t=cross(B-A,D-B)/cross(C-A,D-B);X=A+t*(C-A)
    ok(0<t<1);ck(e*f,a*c+b*d);ck(e/f,(a*d+b*c)/(a*b+c*d));ck(abs(A-X)/abs(X-C),a*d/(b*c));ck(abs(B-X)/abs(X-D),a*b/(c*d))
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':1e-9}))
