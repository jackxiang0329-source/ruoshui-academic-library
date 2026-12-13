from fractions import Fraction as Q
from collections import Counter
C=Counter()
def ck(tag, cond):
    assert cond,tag
    C[tag]+=1
# All masses, endpoints and integrals below are exact rationals.
for n in range(2,9):
    x=[Q(i,n) for i in range(n+1)]
    p=[Q(i+1,sum(range(1,n+2))) for i in range(n+1)]
    q=p[::-1]; h=Q(1,n)
    F=[sum(p[:i+1]) for i in range(n)]
    G=[sum(q[:i+1]) for i in range(n)]
    # Hoeffding covariance, increments on the grid.
    for a in range(1,5):
        for b in range(1,5):
            lhs=sum(w*t**(a+b) for w,t in zip(p,x))-sum(w*t**a for w,t in zip(p,x))*sum(w*t**b for w,t in zip(p,x))
            rhs=sum((x[i+1]**a-x[i]**a)*(x[j+1]**b-x[j]**b)*(F[min(i,j)]-F[i]*F[j]) for i in range(n) for j in range(n))
            ck('covariance kernel',lhs==rhs)
    # Quantile coupling via intersections of mass intervals.
    P=[Q(0)]+F+[Q(1)]; R=[Q(0)]+G+[Q(1)]
    for k in range(2,6):
        lhs=sum(max(Q(0),min(P[i+1],R[j+1])-max(P[i],R[j]))*abs(x[i]-x[j])**k for i in range(n+1) for j in range(n+1))
        rhs=Q(0)
        for i in range(n):
            for j in range(i,n):
                # integral of k(k-1)(t-s)^(k-2) over ordered rectangle/triangle
                w=h**k if i==j else ((j-i+1)**k-2*(j-i)**k+(j-i-1)**k)*h**k
                rhs+=w*(max(Q(0),F[i]-G[j])+max(Q(0),G[i]-F[j]))
        ck('transport crossing identity',lhs==rhs)
    # Mean-preserving spread of each atom to 0 and 1.
    mu=sum(w*t for w,t in zip(p,x)); spread=[1-mu]+[Q(0)]*(n-1)+[mu]
    D=[sum((v-w)*max(Q(0),t-z) for v,w,t in zip(spread,p,x)) for z in x]
    ck('stop loss positivity',min(D)>=0)
    for k in range(2,6):
        lhs=sum((v-w)*t**k for v,w,t in zip(spread,p,x)); rhs=Q(0)
        for i in range(n):
            slope=(D[i+1]-D[i])/h; intercept=D[i]-slope*x[i]
            rhs+=k*(k-1)*(intercept*(x[i+1]**(k-1)-x[i]**(k-1))/(k-1)+slope*(x[i+1]**k-x[i]**k)/k)
        ck('convex gap',lhs==rhs)
    # Weighted Sobolev dual: piecewise constant positive weight.
    for k in range(1,5):
        w=[Q(i+k) for i in range(n)]; d=[f-g for f,g in zip(F,G)]
        energy=sum(h*z*z/v for z,v in zip(d,w)); f=[Q(0)]
        for z,v in zip(d,w): f.append(f[-1]-h*z/v)
        ck('Sobolev dual equality',sum((a-b)*z for a,b,z in zip(p,q,f))==energy)
        ck('Sobolev primal energy',sum(v*(f[i+1]-f[i])**2/h for i,v in enumerate(w))==energy)
print(dict(C)); print('TOTAL',sum(C.values()))
