"""Numerical regression for AGM brackets, elliptic endpoints and Euler integrals."""
import mpmath as mp
mp.mp.dps = 50
checks = 0
errors = []
tol = mp.mpf('1e-32')

def equal(x, y):
    global checks
    err = abs(x-y)/max(1,abs(y))
    assert err < tol, (x,y,err)
    errors.append(err)
    checks += 1

for q in map(mp.mpf, ('1','0.9','0.5','0.1','0.01','1e-4','1e-8','1e-12')):
    K = mp.ellipk(1-q*q)
    E = mp.ellipe(1-q*q)
    # Near q=0 the subtraction 1-q*q loses digits; use a separate reference.
    K = mp.pi/(2*mp.agm(1,q))
    assert abs(K-mp.log(4/q)) <= q/2 + tol
    assert -tol <= E-1 <= q*q*K+tol
    checks += 2
    A, B = mp.mpf(1), q
    for _ in range(8):
        lo, hi = mp.pi/(2*A), mp.pi/(2*B)
        assert lo-tol <= K <= hi+tol
        checks += 1
        equal((hi-lo)/lo,(A-B)/B)
        a, b = (A+B)/2, mp.sqrt(A*B)
        assert a-b <= (A-B)**2/(8*B)+tol
        checks += 1
        A,B = a,b
    # Transform the defining integral with the symmetric half-line split.
    T = 1/mp.sqrt(q)
    equal(2*mp.quad(lambda t: 1/mp.sqrt((1+t*t)*(1+q*q*t*t)), [0,1,T]),K)

for a,b,c in [(mp.mpc('.7','.2'),mp.mpc('1.2','.1'),mp.mpc('2.8','.4')),
              (mp.mpc('-.5','.3'),mp.mpc('.8','-.2'),mp.mpc('2.1','.1')),
              (mp.mpf('-2'),mp.mpf('1.5'),mp.mpf('3'))]:
    for z in (mp.mpc('.3','.4'),mp.mpc('1.4','.6'),mp.mpc('-2','.3')):
        val = mp.quad(lambda t: t**(b-1)*(1-t)**(c-b-1)*(1-z*t)**(-a),[0,.5,1])/mp.beta(b,c-b)
        equal(val,mp.hyp2f1(a,b,c,z))
    equal(mp.hyp2f1(a,b,c,1),mp.gamma(c)*mp.gamma(c-a-b)/(mp.gamma(c-a)*mp.gamma(c-b)))

for y,z in [(mp.mpf(1),mp.mpf(1)),(mp.mpf('.01'),mp.mpf(1)),(mp.mpf(2),mp.mpf(7))]:
    # With exactly one zero, t=u^2 removes the integrable endpoint singularity.
    equal(mp.quad(lambda u: 1/mp.sqrt((u*u+y)*(u*u+z)),[0,1,mp.inf]),mp.elliprf(0,y,z))
print(f'Elliptic/Euler: {checks} numerical comparisons and inequalities passed; max scaled discrepancy {mp.nstr(max(errors),8)}')
