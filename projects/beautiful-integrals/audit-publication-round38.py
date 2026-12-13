"""Frequency-band energy distance bounds and exact finite-part model checks."""
from fractions import Fraction as F
from itertools import product
import mpmath as mp

mp.mp.dps = 35
numeric = 0
for a,b in product(range(1,4), repeat=2):
    X = [(-a,F(1,2)),(a,F(1,2))]
    for Y in [[(-b,F(1,2)),(b,F(1,2))],[(0,F(1,2)),(b,F(1,2))]]:
        def dist(P,Q):
            return sum(p*q*abs(x-y) for x,p in P for y,q in Q)
        def mean(P): return sum(x*p for x,p in P)
        def phi(P,t): return sum(mp.mpf(p.numerator)/p.denominator*mp.exp(1j*t*x) for x,p in P)
        def m(q): return mp.mpf(q.numerator)/q.denominator
        D = 2*dist(X,Y)-dist(X,X)-dist(Y,Y)
        B = dist(X,Y)
        Q = sum(p*x*x for x,p in X+Y)
        for h,T in [(F(1,4),F(5)),(F(1,2),F(12))]:
            band = 2/mp.pi*mp.quad(lambda t: abs(phi(X,t)-phi(Y,t))**2/t**2,[m(h),m(T)])
            error=m(D)-band
            assert -mp.mpf('1e-28')<=error<=2/mp.pi*m(B*B*h+4/T)+mp.mpf('1e-28')
            numeric+=1
            if mean(X)==mean(Y):
                assert error<=2/mp.pi*m(Q*Q*h**3/12+4/T)+mp.mpf('1e-28')
                numeric+=1

# F_R(u)=K*u^alpha+(1-K)*u^(alpha+1/2), 0<=u<=1.
# Check exact pole-subtracted moment and exact distance-truncated remainder
# after cancellation of the logarithmic term (epsilon=q^2).
exact=0
beta=F(1,2)
for alpha,K,q in product([F(1,2),F(1),F(3,2),F(2)], [F(1,4),F(1,2),F(3,4)], [F(1,2),F(1,3),F(1,5),F(1,10)]):
    s=alpha-q
    H=K*alpha/(alpha-s)+(1-K)*(alpha+beta)/(alpha+beta-s)
    C0=(1-K)*(alpha+beta)/beta
    assert H-K*alpha/(alpha-s)==C0-(1-K)*(alpha+beta)*q/(beta*(beta+q))
    exact+=1
    # Remaining power term in the cutoff integral, after removing alpha*K*log(1/epsilon).
    cutoff_regular=(1-K)*(alpha+beta)/beta*(1-q)
    # Independent evaluation of the regular part by the layer-cake identity.
    layer=1+alpha*(1-K)/beta*(1-q)-K-(1-K)*q
    assert layer==cutoff_regular and C0-cutoff_regular==C0*q
    exact+=1
print(f'I517 independent numerical band checks: {numeric}; I888 exact finite-part model checks: {exact}')
