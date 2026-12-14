"""High-precision numerical checks of Barnes contours; not exact proofs."""
import mpmath as mp

mp.mp.dps = 42
checks = 0
errors = []

def check(actual, expected):
    global checks
    err = abs(actual-expected)/max(1,abs(expected))
    assert err < mp.mpf('1e-28'), (actual, expected, err)
    errors.append(err)
    checks += 1

def line(a,z,c):
    def f(t):
        s=c+1j*t
        return mp.gamma(s)*mp.gamma(a-s)*mp.exp(-s*mp.log(z))
    return mp.quad(f,[-mp.inf,-8,0,8,mp.inf])/(2*mp.pi*mp.gamma(a))

for a,z,c in [(mp.mpc('1.7','0.4'),mp.mpc('0.7','0.8'),mp.mpf('.6')),
              (mp.mpf('2.5'),mp.mpc('-.3','0.7'),mp.mpf('1.3')),
              (mp.mpf('1.2'),mp.mpc('2','-1'),mp.mpf('.4'))]:
    check(line(a,z,c),mp.exp(-a*mp.log(1+z)))

for a,z in [(mp.mpf('1.7'),mp.mpf('.3')),(mp.mpf('2.4'),mp.mpc('3','1'))]:
    for N in (0,2):
        left=-N-mp.mpf('.5')
        right=a+N+mp.mpf('.5')
        small=sum((-1)**k*mp.rf(a,k)*z**k/mp.factorial(k) for k in range(N+1))
        large=sum((-1)**k*mp.rf(a,k)*mp.exp(-(a+k)*mp.log(z))/mp.factorial(k) for k in range(N+1))
        target=mp.exp(-a*mp.log(1+z))
        check(small+line(a,z,left),target)
        check(large+line(a,z,right),target)

for a,b,c,d,h in [(mp.mpc('1.2','.2'),mp.mpc('.7','-.3'),mp.mpc('1.3','.4'),mp.mpf('.9'),mp.mpf('.2')),
                  (mp.mpf('-.4'),mp.mpf('.6'),mp.mpf('1.7'),mp.mpc('1.1','.2'),mp.mpf('.8'))]:
    def f(t):
        s=h+1j*t
        return mp.gamma(a+s)*mp.gamma(b+s)*mp.gamma(c-s)*mp.gamma(d-s)
    val=mp.quad(f,[-mp.inf,-8,0,8,mp.inf])/(2*mp.pi)
    target=mp.gamma(a+c)*mp.gamma(a+d)*mp.gamma(b+c)*mp.gamma(b+d)/mp.gamma(a+b+c+d)
    check(val,target)
for a,b,c,d,e,h in [(mp.mpc('1.2','.2'),mp.mpf('.7'),mp.mpf('.8'),mp.mpf('1.3'),mp.mpc('.9','-.2'),mp.mpf('.1')),
                    (mp.mpf('-.3'),mp.mpf('.6'),mp.mpc('.8','.1'),mp.mpf('1.7'),mp.mpf('1.2'),mp.mpf('.5'))]:
    F=a+b+c+d+e
    def f(t):
        s=h+1j*t
        return mp.gamma(a+s)*mp.gamma(b+s)*mp.gamma(c+s)*mp.gamma(d-s)*mp.gamma(e-s)/mp.gamma(F+s)
    val=mp.quad(f,[-mp.inf,-8,0,8,mp.inf])/(2*mp.pi)
    target=mp.fprod(mp.gamma(u+v) for u in (a,b,c) for v in (d,e))/mp.fprod(mp.gamma(F-u) for u in (a,b,c))
    check(val,target)
print(f'Barnes contours: {checks} numerical comparisons passed; max scaled discrepancy {mp.nstr(max(errors),8)}')
