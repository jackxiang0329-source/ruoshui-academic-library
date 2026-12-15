from pathlib import Path
from hashlib import sha1
from cmath import exp
from math import pi
from itertools import combinations
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'cycliccentroids':'1ca83df7d8d1b3244476c315db71da718b2c9900','anticenter':'b5df9fea3267d5d9d3177369d82e2755b5701eec','pedalarea':'30f79e08393e076c2505f5fdf94753be1698df31','pedalinverse':'6300975284e495d648f8746e13a56cef42a9aa9c'}
counts={}; residual=0.; section='hash'
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<1e-9,(section,a,b,e)
    residual=max(residual,e); counts[section]=counts.get(section,0)+1
def ok(v): ck(int(v),1)
def dot(a,b): return (a.conjugate()*b).real
def cross(a,b): return (a.conjugate()*b).imag
def polar(t,r=1): return r*exp(1j*pi*t/180)
def area(T): return sum(cross(T[i],T[(i+1)%len(T)]) for i in range(len(T)))/2
def project(P,A,B): return A+dot(P-A,B-A)/abs(B-A)**2*(B-A)
def pedal(T,P): return [project(P,T[(i+1)%3],T[(i+2)%3]) for i in range(3)]
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
quads=[tuple(polar(t) for t in [0,b,c,d]) for b in [25,60,90] for c in [125,180,210] for d in [235,270,330]]
section='207'
for T in [tuple(polar(t,2.2) for t in [20,65,125,255])]+quads:
    W=sum(T);G=W/4;K=W/3;R=abs(T[0]); U=[(W-A)/3 for A in T]
    for A,V in zip(T,U):ck(V-G,-(A-G)/3);ck(abs(V-K),R/3)
    for i,j in combinations(range(4),2):ck(abs(U[i]-U[j]),abs(T[i]-T[j])/3)
    ck(area(U),area(T)/9)
section='208'
for T in [tuple(polar(t,2.65) for t in [15,70,135,260])]+quads:
    G=sum(T)/4;S=2*G;M=[(T[i]+T[(i+1)%4])/2 for i in range(4)]
    for i in range(4):
        v=T[(i+3)%4]-T[(i+2)%4];ck(dot(S-M[i],v));ck(M[i]+M[(i+2)%4],2*G)
        if abs(T[(i+3)%4]+T[(i+2)%4])<1e-9:ck(S,M[i])
    ck((S+0j)/2,G)
section='209'
triangles=[tuple(polar(t) for t in [0,b,c]) for b in [25,70,120,180] for c in [195,250,310]]
for T,O,R in [((3j,0j,4+0j),2+1.5j,2.5)]+[(T,0j,1) for T in triangles]:
    for P in [O,O+R,O-R,O+.3j*R,O+2j*R,O+(.4+.8j)*R,1.2+1.1j]+list(T):
        U=pedal(T,P)
        for i,F in enumerate(U):
            A,B=T[(i+1)%3],T[(i+2)%3];ck(cross(F-A,B-A));ck(dot(P-F,B-A))
        ck(area(U),area(T)*(R*R-abs(P-O)**2)/(4*R*R))
section='210'
for T,R in [(tuple(polar(t,2) for t in [20,137,244]),2)]+[(T,1) for T in triangles]:
    for P in [.8+.7j,.1+.2j,.2-.35j,2.5+.4j,-.6+1.7j]:
        Q=R*R*P/abs(P)**2;k=R/abs(P);U=pedal(T,P);V=pedal(T,Q)
        ck(abs(P)*abs(Q),R*R);ck(cross(P,Q));ok(dot(P,Q)>0)
        for i,A in enumerate(T):
            ck(abs(Q-A),k*abs(P-A));ck(abs(V[i]-V[(i+1)%3]),k*abs(U[i]-U[(i+1)%3]))
            for Z,F in [(P,U[i]),(Q,V[i])]:
                B,C=T[(i+1)%3],T[(i+2)%3];ck(cross(F-B,C-B));ck(dot(Z-F,C-B))
        ck(area(V),-k*k*area(U));ok(area(V)*area(U)<0)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':1e-9}))
