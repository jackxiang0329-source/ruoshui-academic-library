from pathlib import Path
from hashlib import sha1
from math import sqrt
import sys, json
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'isogonalfixed':'34c4e8c21c0b8cf451a082dfd68b8442427c4fc2','outervecten':'b2779a59ca78a708da4066c94960a6fb4567ca40','bottema':'a8f4b2d9301afc151ace5966f14f6e86ecbefe4d','thebaultsquare':'c23df1743a9e6b56c43dea071851f0147221ed89'}
counts={}; residual=0.; section='hash'
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b)); assert e<1e-9,(section,a,b,e)
    residual=max(residual,e); counts[section]=counts.get(section,0)+1
def ok(x): ck(int(x),1)
def cross(a,b): return (a.conjugate()*b).imag
def dot(a,b): return (a.conjugate()*b).real
def line(P,A,B): ck(cross(P-A,B-A))
def foot(P,A,B): return A+dot(P-A,B-A)/abs(B-A)**2*(B-A)
def area(T): return sum(cross(T[i],T[(i+1)%len(T)]) for i in range(len(T)))/2
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes(); ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='211'
for A,B,C in [(3j,0j,4+0j)]+[(x+y*1j,0j,4+0j) for x in [-2,0,1,2,5] for y in [.5,1,3,6]]:
    T=(A,B,C); a,b,c=abs(B-C),abs(C-A),abs(A-B); P=[]
    for signs in [(1,1,1),(-1,1,1),(1,-1,1),(1,1,-1)]:
        w=[s*t for s,t in zip(signs,[a,b,c])]; ok(sum(w)>0); P.append(sum(t*v for t,v in zip(w,T))/sum(w))
        for t,v in zip(w,[a,b,c]):ck(t*t,v*v)
        Q=[v*v/t for v,t in zip([a,b,c],w)];ck(sum(t*v for t,v in zip(Q,T))/sum(Q),P[-1])
    I,*E=P
    for i in range(3):
        A=T[i]; B=T[(i+1)%3]; C=T[(i+2)%3]; line(I,A,E[i]);line(A,E[(i+1)%3],E[(i+2)%3]);ck(dot(I-A,E[(i+1)%3]-A));
        ds=[abs(cross(Pt-T[j],T[(j+1)%3]-T[j]))/abs(T[(j+1)%3]-T[j]) for Pt in P for j in range(3)]
        for k in range(4):ck(ds[3*k],ds[3*k+1]);ck(ds[3*k+1],ds[3*k+2])
    if T==(3j,0j,4+0j):
        for u,v in zip(P,[1+1j,3-3j,6+6j,-2+2j]):ck(u,v)
section='212'
for u,v in [(4+0j,1+3j)]+[(x+0j,y+z*1j) for x in [1,2,4,7] for y in [-3,0,1,4] for z in [.1,1,3,6]]:
    A,B,C=0j,u,v; X=(u+v+1j*u-1j*v)/2;Y=(v+1j*v)/2;Z=(u-1j*u)/2
    for P,Q,L,M in [(A,X,Y,Z),(B,Y,Z,X),(C,Z,X,Y)]:ck(dot(Q-P,M-L));ck(abs(Q-P),abs(M-L));ck(cross(foot(Q,L,M)-P,Q-P))
    d=area((A,B,C)); S=area((X,Y,Z));ck(S,d+(abs(u)**2+abs(v)**2+abs(u-v)**2)/8);ok(S/d>=1+sqrt(3)/2-1e-9)
    if (u,v)==(4+0j,1+3j):
        H=32/23+24j/23
        for P,Q in [(A,X),(B,Y),(C,Z)]:line(H,P,Q)
        for P,Q in [(X,4+3j),(Y,-1+2j),(Z,2-2j)]:ck(P,Q)
section='213'
for B in [3+0j,2+1j,-1+3j]:
    for C in [1.2+1.5j,1+2j,3-2j,B*(.5+.5j),B*(.5-.5j)]:
        for sign in [-1,1]:
            A=0j; U=A+sign*1j*(A-C); V=B-sign*1j*(B-C);Z=U+V-B;M=(U+V)/2; C0=(A+B-sign*1j*(A-B))/2
            ck(M,(A+B+sign*1j*(A-B))/2);ck(M,(B+Z)/2);ck(Z,sign*1j*(A-B));ck(U-V,2*sign*1j*(C0-C));ck(abs(U-V),2*abs(C-C0));ck(dot(U-A,A-C));ck(abs(U-A),abs(A-C));ck(dot(V-B,B-C));ck(abs(V-B),abs(B-C))
            if B==3 and C==1.2+1.5j and sign==1:ck(U,1.5-1.2j);ck(V,1.5-1.8j);ck(Z,-3j)
section='214'
for u,v in [(3+0j,1+2j)]+[(x+0j,y+z*1j) for x in [1,2,3,5] for y in [-2,0,1,3] for z in [1,2,3,5]]:
    T=(0j,u,u+v,v);M=(u+v)/2;D=cross(u,v);S=[]
    for sign in [-1,1]:
        P=[(T[i]+T[(i+1)%4]+sign*1j*(T[(i+1)%4]-T[i]))/2 for i in range(4)]
        E=[P[(i+1)%4]-P[i] for i in range(4)];S.append(abs(area(P)))
        for i in range(4):ck(abs(E[i]),abs(E[0]));ck(dot(E[i],E[(i+1)%4]));ck(E[(i+1)%4],-sign*1j*E[i]);ck((P[i]+P[(i+2)%4])/2,M)
        ck(S[-1],(abs(u)**2+abs(v)**2)/2-sign*D)
        if sign==-1:ok(abs(E[0])>0)
        else:ok((abs(E[0])<1e-9)==(abs(v-1j*u)<1e-9))
    ck(S[0]-S[1],2*D)
    if (u,v)==(3+0j,1+2j):
        for P,Q in zip([(T[i]+T[(i+1)%4]-1j*(T[(i+1)%4]-T[i]))/2 for i in range(4)],[1.5-1.5j,4.5+.5j,2.5+3.5j,-.5+1.5j]):ck(P,Q)
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_normalized_residual':residual,'tolerance':1e-9}))
