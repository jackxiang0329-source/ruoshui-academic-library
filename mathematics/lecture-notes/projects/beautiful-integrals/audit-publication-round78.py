"""Numerical Bessel damping and equal-scale checks; not rigorous error bounds."""
import mpmath as mp
mp.mp.dps = 32
checks = 0
errors = []
def check(actual, expected, tol='1e-23'):
    global checks
    err = abs(actual-expected)/max(1,abs(expected))
    assert err < mp.mpf(tol), (actual,expected,err)
    errors.append(err)
    checks += 1
for a in map(mp.mpf, ('0.5','1','2','3')):
    for e in map(mp.mpf, ('0.8','2')):
        actual = mp.quad(lambda x: mp.exp(-e*x)*(mp.besselj(0,x)-mp.besselj(0,a*x))/x,[0,1,8,32,mp.inf])
        expected = mp.log(a)+mp.asinh(e/a)-mp.asinh(e)
        check(actual,expected)
        assert abs(expected-mp.log(a)) <= e*abs(1/a-1)
        checks += 1
# Gauss value at 1, checked against the alternative equal-scale Gamma quotient.
for rho in map(mp.mpf, ('0.2','0.5','0.8')):
    for nu,mu in ((mp.mpf('0'),mp.mpf('0')),(mp.mpf('.1'),mp.mpf('.3')),(mp.mpf('.4'),mp.mpf('.2'))):
        A=(rho+nu+mu)/2
        B=(rho+nu-mu)/2
        c=1+nu
        pref=mp.gamma(A)/(2*(2*mp.pi)**rho*mp.gamma(1-B)*mp.gamma(c))
        value=pref*mp.hyp2f1(A,B,c,1)
        expected=mp.gamma(A)*mp.gamma(1-rho)/(2*(2*mp.pi)**rho*mp.gamma(1-B)*mp.gamma(c-A)*mp.gamma(c-B))
        check(value,expected)
# Radial Gaussian transform including zero-frequency bound, independently integrate.
for d in (2,3,4):
    nu=mp.mpf(d)/2-1
    area=2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)
    mass=mp.pi**(mp.mpf(d)/2)
    moment=area*mp.gamma(mp.mpf(d)/2+1)/2
    for r in map(mp.mpf, ('0.1','1','3')):
        val=(2*mp.pi)**(mp.mpf(d)/2)*r**(-nu)*mp.quad(lambda x: mp.exp(-x*x)*mp.besselj(nu,r*x)*x**(nu+1),[0,1,5,mp.inf])
        check(val,mass*mp.exp(-r*r/4))
        assert abs(val-mass)<=r*r*moment/(2*d)
        checks += 1
print(f'Bessel checks: {checks} numerical comparisons/inequalities passed; max scaled discrepancy {mp.nstr(max(errors),8)}')
