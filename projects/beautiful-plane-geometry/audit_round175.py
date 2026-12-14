from pathlib import Path
from hashlib import sha1
from math import sqrt, pi
from cmath import exp
from itertools import combinations
import json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'fermatfourier':'06e0fe9c426db59f0a7248516cb24c3e795efdfc','lester':'b39318a04a9fec16e5ced971a7b39dc5bfd2bfcb','arcmidincenter':'5749357e65a7f4cc658f8feb5327c15a207e3f6b','schiffler':'8f8091180d14a3b19fcd63650bf1a658aca4e26a','cyclicorthocenters':'69fcbee0389a3b000c79ed35755def0e3c3da167','cyclicninecenters':'bcd1f7aa97ccd40b410cb16b4279e6727d418dae'}
counts={}; err=0.; name='hash'; tol=2e-7

def ck(a,b=0):
    global err
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<=tol,(name,a,b,e)
    err=max(err,e); counts[name]=counts.get(name,0)+1

def ok(x): ck(int(x),1)
def cross(a,b): return (a.conjugate()*b).imag
def dot(a,b): return (a.conjugate()*b).real
def line(p,a,b): ck(cross(p-a,b-a)/max(1,abs(b-a)*abs(p-a)))
def polar(t,r=1): return r*exp(1j*pi*t/180)
def sides(T):
    A,B,C=T; return abs(B-C),abs(C-A),abs(A-B)
def center(T):
    A,B,C=T; u=B-A;v=C-A; d=2*cross(u,v); return A+1j*(abs(v)**2*u-abs(u)**2*v)/d

def interior(T):
    w=sides(T);return sum(x*v for x,v in zip(w,T))/sum(w)
def fermat(T):
    w=exp(2j*pi/3);G=sum(T)/3; z=[x-G for x in T];u=sum(x*w**(-i) for i,x in enumerate(z))/3;v=sum(x*w**i for i,x in enumerate(z))/3
    return G-v*u.conjugate()/v.conjugate(),G-u*v.conjugate()/u.conjugate()
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
name='201'
for T in [(0j,4+0j,2.5+3j)]+[(0j,4+0j,x+y*1j) for x in [-2,.2,1,2,3,5] for y in [.5,1.5,3,5]]:
    F1,F2=fermat(T);ok(abs(F1-F2)>0)
    for sign,F in [(1,F1),(-1,F2)]:
        for i,A in enumerate(T):
            B,C=T[(i+1)%3],T[(i+2)%3];D=(B+C)/2+sign*1j*sqrt(3)/2*(C-B)
            ck(abs(B-D),abs(B-C));ck(abs(C-D),abs(B-C));line(F,A,D);ok(sign*cross(C-B,D-B)>0)
    if T==(0j,4+0j,2.5+3j): ck(F1,4.30300620+1.32644382j);ck(F2,2.35514076+1.12723030j)
name='202'
T=(0j,4+0j,3j);F1,F2=fermat(T);F=(162-16*sqrt(3))/193+1j*(384-138*sqrt(3))/193;J=(162+16*sqrt(3))/193+1j*(384+138*sqrt(3))/193;ck(F1,J);ck(F2,F)
O=2+1.5j;N=1+.75j;P=2/3+.5j;L=191/224+167j/84
for X in [F,J,O]:ck(abs(X-L),abs(N-L))
line(P,F,J);line(P,O,N);ck(abs(P-F)*abs(P-J),abs(P-O)*abs(P-N))
for x in [-1,.2,1,2,3,5]:
    for y in [.6,1.5,3,5]:
        T=(0j,4+0j,x+y*1j);a,b,c=sides(T)
        if min(abs(a-b),abs(b-c),abs(c-a))<1e-9: continue
        F,J=fermat(T);O=center(T);G=sum(T)/3;N=(3*G-O)/2;P=2*G-O;L=center((F,J,O));ck(abs(N-L),abs(F-L));line(P,F,J);line(P,O,N);ck(abs(P-F)*abs(P-J),abs(P-O)*abs(P-N))
name='203'
for T in [(3j,0j,4+0j)]+[(x+y*1j,0j,4+0j) for x in [-2,0,1,2,3,5] for y in [.5,2,4,7]]:
    A,B,C=T;I=interior(T);M=center((I,B,C));O=center(T);line(I,A,M);ck(abs(M-O),abs(A-O));ck(abs(M-I),abs(M-B));ck(abs(M-B),abs(M-C));ok(dot(I-A,M-I)>0)
    if T==(3j,0j,4+0j):ck(I,1+1j);ck(M,2-1j)
name='204'
for T in [(.9+3.1j,0j,4.3+0j)]+[(x+y*1j,0j,4+0j) for x in [-2,0,1,2,3,5] for y in [.5,2,4,7]]:
    a,b,c=sides(T);p=(a+b+c)/2;w=[s*(p-s)/(2*p-s) for s in [a,b,c]];S=sum(x*v for x,v in zip(w,T))/sum(w);I=interior(T);O=center(T);G=sum(T)/3;line(S,O,G)
    Ms=[]
    for i in range(3):
        U=(I,T[(i+1)%3],T[(i+2)%3]);M=center(U);Ga=sum(U)/3;line(S,M,Ga);Ms.append(M)
    if T==(.9+3.1j,0j,4.3+0j):
        for X,Y in zip([I,O,G,S]+Ms,[1.4634578+1.0990108j,2.15+1.0564516j,1.7333333+1.0333333j,1.8309230+1.0387480j,2.15-1.3390838j,3.7640012+2.8266465j,-.1505434+1.7243513j]):ck(X,Y)
name='205'
for T in [tuple(polar(t,2.25) for t in [10,85,160,260])]+[tuple(polar(t) for t in [0,b,c,d]) for b in [35,60,90] for c in [130,180,215] for d in [240,290,330]]:
    W=sum(T);S=W/2;H=[W-A for A in T];R=abs(T[0]);
    for i,A in enumerate(T):
        U=[T[j] for j in range(4) if j!=i];ck((A+H[i])/2,S);ck(abs(H[i]-W),R)
        for j in range(3):ck(dot(H[i]-U[j],U[(j+1)%3]-U[(j+2)%3]))
    for i,j in combinations(range(4),2):ck(abs(T[i]-T[j]),abs(H[i]-H[j]))
name='206'
for T in [tuple(polar(t,2) for t in [30,125,215,305])]+[tuple(polar(t) for t in [0,b,c,d]) for b in [35,60,90] for c in [130,180,215] for d in [240,290,330]]:
    W=sum(T);S=W/2;R=abs(T[0]);N=[(W-A)/2 for A in T];V=W/3
    for i,A in enumerate(T):ck(N[i]-V,-(A-V)/2);ck(abs(S-N[i]),R/2)
    for i,j in combinations(range(4),2):
        M=sum(T[k] for k in range(4) if k not in [i,j])/2;ck(M,N[i]+N[j]-S);ck(abs(M-N[i]),R/2);ck(abs(M-N[j]),R/2);ck(abs(N[i]-N[j]),abs(T[i]-T[j])/2)
        if abs(T[i]+T[j])<1e-9:ck(M,S);ck(abs(N[i]-N[j]),R)
        else:ok(abs(M-S)>0)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':err,'tolerance':tol}))
