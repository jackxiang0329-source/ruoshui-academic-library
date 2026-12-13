"""Exact finite regressions for round 136; not a general proof."""
from fractions import Fraction as F
from itertools import product

count=0
cases={}
def check(ok):
    global count
    assert ok, count
    count+=1

def mark(key): cases[key]=cases.get(key,0)+1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def inv(a): return scale(1/norm(a),a)
def unit(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))
units=[unit(F(j,5)) for j in range(-10,11)]+[(F(-1),F(0))]

# 041: exact inverse circle equation, including circles through the origin.
for u0,u1,r in product(range(-3,4),range(-3,4),range(1,5)):
    u=(F(u0),F(u1)); r=F(r); p=norm(u)-r*r
    for v in units:
        X=add(u,scale(r,v))
        if norm(X)==0: continue
        Y=inv(X)
        check(p*norm(Y)-2*dot(u,Y)+1==0 and inv(Y)==X)
        if p: check(norm(sub(Y,scale(1/p,u)))==r*r/(p*p))
        else: check(2*dot(u,Y)==1)
        mark('inversion')

# 045: rational circle points on the arc through M, including major arcs.
for T in [F(1,4),F(1,2),F(1),F(2),F(4),F(8)]:
    A,C=unit(-T),unit(T); M=(F(1),F(0))
    for j in range(20):
        B=unit(T*F(j,20)); v=sub(B,A); q=dot(sub(M,A),v)/norm(v)
        check(norm(v)>=norm(sub(C,B)) and F(1,2)<q<=1)
        check((2*q-1)**2*norm(v)==norm(sub(C,B)))
        check((B==M)==(norm(v)==norm(sub(C,B))))
        mark('broken_chord')

# 046: exact region equivalence and chain separation, all n including zero.
for R,r in [(F(5),F(2)),(F(7),F(3)),(F(4),F(1)),(F(5),F(4))]:
    for x,y in product(range(-10,21),range(-12,13)):
        X=(F(x,3),F(y,3)); q=norm(X)
        if q==0: continue
        Y=inv(X)
        check((q<=2*R*X[0] and q>=2*r*X[0])==(F(1,2)/R<=Y[0]<=F(1,2)/r))
        check((X[1]>0)==(Y[1]>0) and (X[1]<0)==(Y[1]<0))
        mark('strip')
    chain=[]
    for n in range(16):
        d=R*r+n*n*(R-r)**2; x=R*r*(R+r)/d; t=R*r*(R-r)/d; h=2*n*t
        P=(x,h); chain.append((P,t))
        check(norm(sub(P,(R,0)))==(R-t)**2 and norm(sub(P,(r,0)))==(r+t)**2)
        check(t>0 and (n==0 or h>t))
        mark('chain_circles')
    for i in range(16):
        for j in range(i+1,16):
            P,t=chain[i]; Q,u=chain[j]
            check(norm(sub(P,Q))-(t+u)**2==4*((i-j)**2-1)*t*u)
            mark('chain_pairs')

# 047: squared tangencies and positivity of all required distances.
for a,b in product([F(i,3) for i in range(1,21)],repeat=2):
    t=a*b/(a+b); h2=4*a*t
    check(0<t<min(a,b) and h2>t*t and a+b-t>0)
    check((a-t)**2+h2==(a+t)**2)
    check((a-b-t)**2+h2==(a+b-t)**2)
    mark('twins')

# 051: use coordinates in units of side length and altitude, signed distances / altitude.
for x,y in product([F(i,8) for i in range(-16,25)],repeat=2):
    d=(y, x-y/2, 1-x-y/2)
    check(sum(d)==1)
    check(sum(map(abs,d))==1+2*sum(-v for v in d if v<0))
    check((sum(map(abs,d))==1)==(y>=0 and y/2<=x<=1-y/2))
    mark('viviani')

# 053: antipodal endpoints, horizontal line through A.
for A in units:
    x,y=A
    if x==0: continue
    B,C=(F(0),F(1)),(F(0),F(-1)); D=(F(0),y)
    check(-1<y<1 and D[1]==A[1])
    check((1-y)/(1+y)==norm(sub(A,B))/norm(sub(A,C)))
    mark('parallel_tangents')

# 054: exact determinant, normalization, and concurrency equivalence.
for x,y,z in product([F(i,j) for i,j in [(1,5),(1,3),(1,2),(1,1),(2,1),(3,1),(5,1)]],repeat=3):
    a,b,c=(x*y,F(1),x),(y,y*z,F(1)),(F(1),z,x*z)
    det=lambda m: m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
    rows=(a,b,c); N=[scale(1/sum(v),v) for v in rows]
    check(all(min(v)>0 and sum(v)==1 for v in N))
    check(det(rows)==(x*y*z-1)**2)
    check(det(N)==(x*y*z-1)**2/((x*y+x+1)*(y*z+y+1)*(z*x+z+1)))
    check((det(N)==0)==(N[0]==N[1]==N[2])==(x*y*z==1))
    mark('routh')
print(f'round136: {count} exact assertions passed')
print(cases)
