from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt, sin, cos, pi
from random import Random
from pathlib import Path
from hashlib import sha1
import re, json, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'figures'
expected={'brouwertriangle':'106a4cd40edc011604abafc26b23e07f9c3a8769','colorfulcaratheodory':'ad72f493b2fa48b466e43c5595846fc096ce8f7c','cliffordchain':'cc1280cf8b695b3b68e46a58dd180f5ef5ac8164','miquellinechain':'711fba43d35544c7a8040f0e51b4c9e88b13ba41'}
counts={};section='hash';residual=0.;tol=2e-8
def ok(v):
    assert v,section
    counts[section]=counts.get(section,0)+1
def ck(a,b=0):
    global residual
    e=abs(a-b)/max(1,abs(a),abs(b));ok(e<=tol);residual=max(residual,e)
def sub(p,q):return tuple(x-y for x,y in zip(p,q))
def add(p,q):return tuple(x+y for x,y in zip(p,q))
def mul(k,p):return tuple(k*x for x in p)
def dot(p,q):return sum(x*y for x,y in zip(p,q))
def cross(p,q):return p[0]*q[1]-p[1]*q[0]
def sq(p):return dot(p,p)
for n,h in expected.items():
    b=(root/(n+'.tex')).read_bytes();ok(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h)
section='259'
for g in [(F(1,3),)*3,(F(1,7),F(2,7),F(4,7)),(F(1,5),F(1,5),F(3,5))]:
    for N in range(1,26):
        V=[(i,j) for i in range(N+1) for j in range(N-i+1)];T=[((i,j),(i+1,j),(i,j+1)) for i,j in V if i+j<N]+[((i+1,j),(i,j+1),(i+1,j+1)) for i,j in V if i+j<N-1];ok(len(T)==N*N)
        X={p:(F(p[0],N),F(p[1],N),1-F(sum(p),N)) for p in V};lab={}
        for p,x in X.items():
            f=mul(F(1,2),add(x,g));ok(sum(f)==1 and min(f)>=0)
            if x==f:lab[p]=next(i for i,v in enumerate(x) if v>0)
            else:lab[p]=next(i for i in range(3) if x[i]>f[i]);ok(x[lab[p]]>0)
        full=[t for t in T if len({lab[p] for p in t})==3];ok(len(full)%2==1)
        for t in full:
            for p in t:ok(max(abs(a-b) for a,b in zip(X[p],g))<=F(2,N))
    x=(F(1),F(0),F(0))
    for k in range(10):ok(sub(x,g)==mul(F(1,2)**k,sub((1,0,0),g)));x=mul(F(1,2),add(x,g))
section='260'
O=(F(0),F(0))
def nearest(T):
    a,b,c=T;den=cross(sub(b,a),sub(c,a))
    if den:
        u=cross(mul(-1,a),sub(c,a))/den;v=cross(sub(b,a),mul(-1,a))/den
        if u>=0 and v>=0 and u+v<=1:return O
    Q=list(T)
    for a,b in combinations(T,2):
        w=sub(b,a)
        if sq(w):Q.append(add(a,mul(max(F(0),min(F(1),-dot(a,w)/sq(w))),w)))
    return min(Q,key=sq)
rng=Random(189);sets=[]
for _ in range(60):
    S=[]
    for i in range(3):
        a=tuple(F(rng.randrange(-4,5)) for _ in range(2));b=tuple(F(rng.randrange(-4,5)) for _ in range(2));S.append((a,b,mul(-1,add(a,b))))
    sets.append(S)
for S in sets:
    ok(all(nearest(t)==O for t in S));P=list(product(*S));ok(any(nearest(t)==O for t in P))
    for T in P:
        p=nearest(T)
        if p==O:continue
        ok(all(dot(p,sub(x,p))>=0 for x in T))
        for i in range(3):
            a,b=[T[j] for j in range(3) if j!=i];w=sub(b,a)
            on=(p==a if not sq(w) else cross(sub(p,a),w)==0 and 0<=dot(sub(p,a),w)<=sq(w))
            if on:break
        else:raise AssertionError('support face missing')
        q=min(S[i],key=lambda x:dot(p,x));ok(dot(p,q)<=0);U=list(T);U[i]=q;ok(sq(nearest(U))<sq(p))
# Exact angular construction: selected points at 90, 30, 240 degrees, positive barycentric weights.
V=[(0.,2.),(sqrt(3),1.),(-.8,-.8*sqrt(3))];a,b,c=V;D=cross(sub(b,a),sub(c,a));u=cross(mul(-1,a),sub(c,a))/D;v=cross(sub(b,a),mul(-1,a))/D;ok(min(u,v,1-u-v)>0)
def circle(p,q,r):
    u,v=sub(q,p),sub(r,p);a=sq(p)-sq(q);b=sq(p)-sq(r);d=cross(u,v);ok(d!=0)
    A=(a*v[1]-b*u[1])/d;B=(u[0]*b-v[0]*a)/d;return (A,B,-sq(p)-A*p[0]-B*p[1])
def evalc(c,p):return sq(p)+dot(c[:2],p)+c[2]
def second(c,d,p):
    w=(c[1]-d[1],d[0]-c[0]);t=-(2*dot(p,w)+dot(c[:2],w))/sq(w);ok(t!=0);return add(p,mul(t,w))
def chain(lines):
    lines=[tuple(map(F,l)) for l in lines];P={};C={}
    for i,j in combinations(range(len(lines)),2):
        m,b=lines[i];n,c=lines[j];x=(c-b)/(m-n);P[i,j]=(x,m*x+b)
    for k in range(3,len(lines)+1):
        for S in combinations(range(len(lines)),k):
            T=list(combinations(S,k-1))
            if k%2:
                C[S]=circle(*(P[t] for t in T[:3]));ok(all(evalc(C[S],P[t])==0 for t in T))
            else:
                L=tuple(sorted(set(T[0])&set(T[1])));P[S]=second(C[T[0]],C[T[1]],P[L]);ok(all(evalc(C[t],P[S])==0 for t in T))
                for a,b in combinations(T,2):
                    low=P[tuple(sorted(set(a)&set(b)))];ok(low!=P[S]);ok(all(evalc(C[c],low)!=0 for c in T if c!=a and c!=b))
    return P,C
L=[(-2,7),(1,2),(3,3),(0,-3),(-3,8),(-1,-7)]
section='262'
P,C=chain(L);p=P[tuple(range(6))];ok(p==(F(-66653,15578),F(59523,15578)))
Q,D=chain([(0,0),(1,2),(-2,3),(3,-1),(-1,-3),(2,5),(5,7)])
ok(Q[tuple(range(6))]==(F(-601,318),F(21,106)));ok(D[tuple(range(7))]==(F(22537,5706),F(-233,2853),F(132485,34236)))
def check_draw(name,p,cs):
    R=[sqrt(float(a*a/4+b*b/4-c)) for a,b,c in cs];s=1.55/max(R);seq=[1,2,3,4,5,0]
    rows=re.findall(r'\(([-.\d]+),([-.\d]+)\) circle \(([-.\d]+)\)',(root/(name+'.tex')).read_text());ok(len(rows)==6)
    for row,i in zip(rows,seq):
        a,b,c=cs[i];x,y,r=map(float,row);ck(x,float(-a/2-p[0])*s);ck(y,float(-b/2-p[1])*s);ck(r,R[i]*s);ck(sqrt(x*x+y*y),r)
cs=[C[S] for S in combinations(range(6),5)][::-1];check_draw('miquellinechain',p,cs)
section='261'
o=(F(0),F(1))
def invp(p):
    d=sub(p,o);return mul(1/sq(d),d)
def invc(c):
    a,b,_=c;d=evalc(c,o);return ((a+2*o[0])/d,(b+2*o[1])/d,1/d)
I={S:invp(x) for S,x in P.items()};J={S:invc(c) for S,c in C.items()};I[()]=O
for i,(m,b) in enumerate(L):
    k=F(b)-1;J[(i,)]=(F(m)/k,-1/k,F(0));ok(evalc(J[(i,)],O)==0)
for S,p0 in I.items():
    if not S:continue
    T=list(combinations(S,len(S)-1));ok(all(evalc(J[t],p0)==0 for t in T))
    lo=tuple(sorted(set(T[0])&set(T[1])));ok(second(J[T[0]],J[T[1]],I[lo])==p0)
    for a,b in combinations(T,2):
        low=I[tuple(sorted(set(a)&set(b)))];ok(low!=p0);ok(all(evalc(J[c],low)!=0 for c in T if c!=a and c!=b))
for S,c in J.items():
    if len(S)==1:continue
    T=list(combinations(S,len(S)-1));ok(circle(*(I[t] for t in T[:3]))==c);ok(all(evalc(c,I[t])==0 for t in T))
check_draw('cliffordchain',I[tuple(range(6))],[J[S] for S in combinations(range(6),5)][::-1])
print(json.dumps({'counts':counts,'total':sum(counts.values()),'max_rounded_figure_residual':residual,'rounded_figure_tolerance':tol,'colorful_instances':len(sets),'brouwer_grid_cases':75}))
