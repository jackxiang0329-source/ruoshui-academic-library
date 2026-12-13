"""Exact finite regressions for conics and billiards; not a general proof."""
from fractions import Fraction as F
from itertools import combinations, product
count = 0
def check(ok):
    global count
    assert ok, count
    count += 1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def qdot(a,b,A,B): return a[0]*b[0]/A+a[1]*b[1]/B

def reflect(w,N): return sub(w,scale(2*dot(w,N)/norm(N),N))
pts=[((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in (F(j,5) for j in range(-10,11))]+[(F(-1),F(0))]
# 268: midpoint line and sign-invariant endpoint parameter.
for a,b in [(F(5),F(3)),(F(4),F(2)),(F(1),F(1))]:
    A,B=a*a,b*b
    Xs=[(a*x,b*y) for x,y in pts]
    for X,Y in combinations(Xs,2):
        m=scale(F(1,2),add(X,Y)); v=scale(F(1,2),sub(X,Y))
        q=qdot(v,v,A,B); fm=qdot(m,m,A,B)-1
        check(q>0 and qdot(v,m,A,B)==0)
        check(-fm/q==1 and -(-fm)/(-q)==1)
# 269: tangent intercepts of xy=k.
for k,u in product([F(-5),F(-1),F(1),F(7)],[F(j,3) for j in range(-15,16) if j]):
    v=k/u; M=(2*u,F(0)); N=(F(0),2*v)
    check(scale(F(1,2),add(M,N))==(u,v))
    check(M[0]*N[1]==4*k)
    check(abs(M[0]*N[1])/2==2*abs(k))
# 270: focal reflection; 3-4-5 and 5-12-13 ellipses.
for a,b,c in [(F(5),F(3),F(4)),(F(13),F(12),F(5))]:
    for x,y in pts:
        X=(a*x,b*y); r=a-c*x; s=a+c*x
        u=scale(1/r,sub(X,(c,F(0)))); v=scale(1/s,sub(X,(-c,F(0))))
        N=add(u,v)
        check(r>0 and s>0 and norm(u)==norm(v)==1)
        check(norm(N)>0 and reflect(u,N)==scale(-1,v))
# 273: exact squared coordinates, two parameters, and orthogonality.
for A,B in [(F(9),F(4)),(F(25),F(9)),(F(16),F(15))]:
    for i,j in product(range(1,21),repeat=2):
        lam=B-F(i,3); mu=B+(A-B)*F(j,21)
        x2=(A-lam)*(A-mu)/(A-B); y2=(B-lam)*(mu-B)/(A-B)
        check(x2>0 and y2>0)
        for t in (lam,mu):
            check(x2/(A-t)+y2/(B-t)==1)
            check(t*t+(x2+y2-A-B)*t+A*B-B*x2-A*y2==0)
        check(x2/((A-lam)*(A-mu))+y2/((B-lam)*(B-mu))==0)
# 276/277: exact chord/caustic identity, reflection and normal reversal bound.
for a,b in [(F(4),F(3)),(F(5),F(2)),(F(3),F(3))]:
    A,B=a*a,b*b
    for (x0,y0),w0 in product(pts,pts):
        X=(a*x0,b*y0); w=w0; d=qdot(X,w,A,B)
        if d==0: continue
        if d>0: w=scale(-1,w); d=-d
        eta=A*B*d*d; n=(-w[1],w[0]); h=dot(n,X)
        check(0<eta<=A)
        check(A*n[0]**2+B*n[1]**2-h*h==eta)
        t=-2*d/qdot(w,w,A,B); Y=add(X,scale(t,w))
        check(t>0 and qdot(Y,Y,A,B)==1)
        N=(Y[0]/A,Y[1]/B); v=reflect(w,N)
        check(norm(v)==1 and qdot(Y,v,A,B)==d)
        if eta<B: check(v!=scale(-1,w))
        else: check(A*B*norm(N)>=B)
# 279: rational integral evaluation (area, first moment, fraction of height).
for d in (F(i,7) for i in range(1,101)):
    area=2*(d**3-d**3/3); moment=d**5-d**5/5
    check(area>0 and moment/area==3*d*d/5)
    check(d*d-moment/area==2*d*d/5)
print(f'round132: {count} exact assertions passed')
