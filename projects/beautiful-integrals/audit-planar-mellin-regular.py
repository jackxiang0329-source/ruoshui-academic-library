from collections import Counter
import mpmath as mp

mp.mp.dps = 45
checks = Counter()
worst = mp.mpf('0')

def check(kind, actual, expected, tol='1e-20'):
    global worst
    err = abs(actual - expected) / max(1, abs(expected))
    worst = max(worst, err)
    assert err < mp.mpf(tol), (kind, mp.nstr(err, 20))
    checks[kind] += 1

for q in range(4):
    for z in (mp.mpf('0.25'), mp.mpf('0.75')):
        numerical = mp.quad(lambda t: mp.exp(-z*t) * t**q, [0, 1, mp.inf])
        check('Mellin logarithmic pole', numerical, mp.factorial(q) / z**(q + 1))

for kappa in (2, 3, 4):
    moment = mp.quad(lambda u: kappa*u**(kappa-1)*mp.exp(-u**kappa)*mp.log(u), [0, 1, mp.inf])
    check('exponential cutoff constant', moment, -mp.euler/kappa)
for kappa in (2, 3):
    for b in (1, 2, 3):
        moment = mp.quad(lambda u: b*kappa*u**(kappa-1)*(1+u**kappa)**(-b-1)*mp.log(u), [0, 1, mp.inf])
        check('rational cutoff constant', moment, (-mp.euler-mp.digamma(b))/kappa)

for kappa, c in ((2, mp.mpf('0.5')), (3, mp.mpf('2')), (4, mp.mpf('3'))):
    value = mp.quad(lambda u: (mp.exp(-(u/c)**kappa)-mp.exp(-u**kappa))/u, [0, 1, mp.inf])
    check('relative cutoff scale', value, mp.log(c))

for m in range(4):
    f = lambda x: mp.log(x)**m/x
    for T in (12, 20, 40):
        N = 3
        actual = mp.quadosc(lambda x: mp.cos(x)*f(x), [mp.mpf(T), mp.inf], omega=1)
        approx = mp.mpf('0')
        for k in range(N):
            fk = mp.diff(f, mp.mpf(T), k)
            approx += mp.re(mp.exp(1j*T)*(-1)**(k+1)*fk/(1j)**(k+1))
        scaled = abs(actual-approx)/(mp.mpf(T)**(-N-1)*max(1, mp.log(T)**m))
        assert scaled < 10, ('oscillatory tail expansion', m, T, mp.nstr(scaled, 16))
        checks['oscillatory tail expansion'] += 1

for p in (mp.mpf('2'), mp.mpf('1.5')):
    for T in (10, 100, 1000):
        numeric = mp.quad(lambda t: t**(-p), [mp.log(T), mp.inf])
        check('regular variation convergent tail', numeric, mp.log(T)**(1-p)/(p-1))
for p in (mp.mpf('0.5'), mp.mpf('1')):
    for T in (10, 100, 1000):
        numeric = mp.quad(lambda t: t**(-p), [1, mp.log(T)])
        exact = (mp.log(T)**(1-p)-1)/(1-p) if p != 1 else mp.log(mp.log(T))
        check('regular variation divergent primitive', numeric, exact)

print(dict(checks))
print('total', sum(checks.values()))
print('max scaled identity error', mp.nstr(worst, 14))
