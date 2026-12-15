from collections import Counter, defaultdict
import mpmath as m
m.mp.dps = 40
checks = Counter()
worst = m.mpf(0)
def check(kind, x, y):
    global worst
    err = abs(x-y)/max(1,abs(y))
    worst = max(worst, err)
    assert err < m.mpf('1e-18'), (kind, err)
    checks[kind] += 1

def mean(a):
    p = {0: m.mpc(1)}
    for b in a:
        q = defaultdict(lambda: m.mpc(0))
        for f,c in p.items():
            q[f] += c/2
            q[f+b] += c/(4j)
            q[f-b] -= c/(4j)
        p = q
    return p[0].real
for a in [(1,)*5,(1,)*6,(1,2,3,4,5),(1,1,2,3,5),(2,3,5,7,11,13)]:
    N = sum(a)+1
    direct = sum(m.fprod(m.cos(b*m.pi*k/N-m.pi/4)**2 for b in a) for k in range(N))/N
    check('frequency mean',mean(a),direct)
for n in range(5,11):
    check('equal-step mean',mean((1,)*n),m.binomial(2*n,n)/4**n)

def J(d):
    return 2*m.gamma(2-d)/d*(m.log(2) if d==1 else (2**(d-1)-1)/(d-1))
for d in map(m.mpf,['.5','1','1.5']):
    # reciprocal variable on [1,infinity); expm1 avoids cancellation at zero
    low=m.quad(lambda v: 2*v**(-1-2*d)*m.expm1(-v*v)**2,[0,1])
    high=m.quad(lambda v: 2*v**(2*d-1)*m.expm1(-1/(v*v))**2,[0,1])
    check('heat Mellin constant',low+high,J(d))
for d in map(m.mpf,['.5','1','1.5']):
    for r in map(m.mpf,['.3','2','5']):
        low=m.quad(lambda v:2*v**(-1-2*d)*m.expm1(-r*r*v*v)**2,[0,1])
        high=m.quad(lambda v:2*v**(2*d-1)*m.expm1(-r*r/(v*v))**2,[0,1])
        check('fractional scale identity',low+high,r**(2*d)*J(d))
print(dict(checks))
print('total',sum(checks.values()),'max scaled error',m.nstr(worst,12))
