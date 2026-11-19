"""Recompute selected definite integrals, series coefficients and boundary values."""

from pathlib import Path
import json
import sympy as s

x,t,R,a,b = s.symbols('x t R a b', positive=True)
u=s.Symbol('u', real=True)
z=s.Symbol('z', positive=True)
checks={}

def exact(label,lhs,rhs):
    assert s.simplify(lhs-rhs)==0, (label,lhs,rhs)
    checks[label]='pass'

exact('511: right branch primitive',s.integrate(x,(x,0,1))+s.integrate(t+1,(t,1,R)),R**2/2+R-1)
exact('511: continuous joining', (R/2+1-1/R).subs(R,1), s.Rational(1,2))
exact('558: scaled definite integral', s.integrate(s.sqrt(1-z**2),(z,s.Rational(1,2),s.sqrt(3)/2)),s.pi/12)
exact('572: parameter interval bound', (t+a*a/t)-(1+a*a),(t-1)*(t-a*a)/t)
exact('580: exact antiderivative', s.diff(x*s.log(1+1/x),x),s.log(1+1/x)-1/(1+x))
exact('592: derivative of the weight',s.diff(s.sqrt(x)/(x+100),x),(100-x)/(2*s.sqrt(x)*(x+100)**2))
exact('596: first-order term',s.diff((1-u)**(-s.Rational(1,3)),u).subs(u,0),s.Rational(1,3))
exact('596: nonzero second-order term',s.diff((1-u)**(-s.Rational(1,3)),u,2).subs(u,0)/2,s.Rational(2,9))
exact('598: completing the square', x*x+2*x+2,(x+1)**2+1)
for n in range(1,4):
    exact(f'598: n={n}',s.integrate((1+u*u)**(-n),(u,-s.oo,s.oo)),s.factorial2(2*n-3)*s.pi/s.factorial2(2*n-2))
for N in range(1,7):
    p=s.Rational(3,2)
    exact(f'602: finite sum with N={N}',
    sum(n*(n**(-p)-(n+1)**(-p)) for n in range(1,N+1)),
    sum(n**(-p) for n in range(1,N+1))-N*(N+1)**(-p))
exact('603: x→1 limit',s.limit(s.log(x)/(1-x),x,1,dir='-'),-1)
exact('605: finite-part antiderivative for n=1', s.diff(-s.exp(-a*x)*(x/a+1/a**2),x), x*s.exp(-a*x))
exact('606: ten factorial',s.factorial(10),3628800)
exact('609: second substitution integrand',(1+x**(-2))/((x-1/x)**2+2),(1+x*x)/(1+x**4))
q=s.Symbol('q', real=True, nonzero=True)
primitive=s.exp(q*t)/q
exact('619: finite parameter integral for x≠1',s.diff(primitive,t),s.exp(q*t))
exact('619: closed form away from x=1',primitive.subs(t,b)-primitive.subs(t,a),(s.exp(q*b)-s.exp(q*a))/q)
exact('619: removable x=1 value',s.limit((s.exp(q*b)-s.exp(q*a))/q,q,0),b-a)
exact('619: integrated logarithmic ratio',s.integrate(-1/(1+t),(t,b,a)),s.log(1+b)-s.log(1+a))
exact('620: closed-form derivative',s.diff(s.pi*s.log((1+s.sqrt(1-x*x))/2),x),s.pi/x*(1-1/s.sqrt(1-x*x)))
exact('624: scale expression',(x/(1+a*a*x**3)).subs(x,u/a**s.Rational(2,3)), a**(-s.Rational(2,3))*u/(1+u**3))
exact('628: angular integral',s.integrate(t*s.sin(t),(t,0,s.pi/2)),1)
exact('629: nonuniform-tail witness', (s.exp(-a*R)*(R/a+1/a**2)).subs(a,1/R), 2*R*R/s.E)
exact('639: middle singularity derivative',s.diff(x*x-x**(-2),x).subs(x,1),4)
exact('642: Gaussian exponent after substitution',x*x+a*a/x**2,(x-a/x)**2+2*a)
exact('643: finite-cutoff antiderivative',s.diff((1-s.exp(-t*x*x))/(2*t),x),x*s.exp(-t*x*x))
exact('643: result derivative',s.diff(s.log(a)/2,a),1/(2*a))
exact('646: tangent substitution decomposition',1/((1+u*u)*(1+a*a+a*a*u*u)),1/(1+u*u)-a*a/(1+a*a+a*a*u*u))
exact('646: positive branch derivative',s.diff(s.pi/2*(1+a-s.sqrt(1+a*a)),a),s.pi/2*(1-a/s.sqrt(1+a*a)))
exact('646: origin from the positive side',s.limit(s.pi/2*(1+a-s.sqrt(1+a*a))/a,a,0,dir='+'),s.pi/2)
exact('648: weight derivative',s.diff(x**a/(x+10),x),x**(a-1)*(10*a-(1-a)*x)/(x+10)**2)
for N in range(1, 6):
    terms = s.symbols(f'a1:{N+2}')
    exact(f'649: finite telescoping N={N}',
          sum(j*(terms[j-1]-terms[j]) for j in range(1,N+1)),
          sum(terms[:-1])-N*terms[-1])

positive_x=s.Symbol('positive_x', positive=True)
f=1/(positive_x**2*s.log(positive_x))
primitive=-1/(positive_x*s.log(positive_x))+1/(positive_x*s.log(positive_x)**2)
exact('658: second integration by parts',s.diff(primitive,positive_x),
      f-2/(positive_x**2*s.log(positive_x)**3))
exact('663: logarithmic derivative',s.diff(-(1+1/x)*s.log(x),x),
      (s.log(x)-1-x)/x**2)
exact('687(1): geometric difference',x/(1-x)-x**2/(1-x**2),x/(1-x**2))
assert s.Rational(3,2)*(8-2*s.sqrt(3)) > 4+s.pi**2/4
checks['704: subsequential bounds are strictly separated']='pass'
exact('705: inverse square difference',s.limit(1/s.sin(u)**2-1/u**2,u,0),s.Rational(1,3))
exact('706: partial fractions',t/(1+t**3),
      -1/(3*(1+t))+(t+1)/(3*(t**2-t+1)))
exact('706: exact series sum',s.integrate(t/(1+t**3),(t,0,1)),
      s.pi/(3*s.sqrt(3))-s.log(2)/3)
exact('708: alternating harmonic integral',s.integrate(1/(1+t),(t,0,1)),s.log(2))
exact('717: right derivative',s.diff(s.log(1+s.exp(-u)),u).subs(u,0),-s.S.Half)
exact('722: Taylor polynomial through degree 5',
      s.series(s.exp(s.sin(u)),u,0,6).removeO(),1+u+u**2/2-u**4/8-u**5/15)
exact('729: exact integral',s.integrate(s.log(1+t)/t,(t,0,1)),s.pi**2/12)
exact('731: logarithmic endpoint exponent',
      s.limit((1+u)*s.log(1+u)/u**2-1/u,u,0),s.S.Half)
exact('733(1): primitive derivative',
      s.diff(s.log((1+u)/(1-u))/4+s.atan(u)/2,u),1/(1-u**4))
exact('733(2): generating function',
      s.diff(1/(1-u),u,2)*u+3*s.diff(1/(1-u),u),(3-u)/(1-u)**3)
exact('736: exact series sum',s.integrate(t*(s.exp(t)-1),(t,0,1)),s.S.Half)
exact('743: real logarithmic value',-s.E*s.log(1-1/s.E),s.E*(1-s.log(s.E-1)))
exact('746: generating function',u*s.diff(1/(1-u),u),u/(1-u)**2)
exact('748: asymptotic coefficient',s.limit(s.log(s.cos(u))/u**2,u,0),-s.S.Half)
exact('757: left endpoint value',(((1-u)*s.log(1-u)+u)/u).subs(u,-1),1-2*s.log(2))

n=s.Symbol('n', positive=True, integer=True)
exact('760: sine coefficient',
      (s.integrate(u*s.sin(n*u),(u,0,s.pi))
       +s.pi*s.integrate(s.sin(n*u),(u,s.pi,2*s.pi)))/s.pi,-1/n)
exact('761: sine coefficient',s.integrate((2*u+1)*s.sin(n*s.pi*u),(u,0,1)),
      (1-3*(-1)**n)/(n*s.pi))
exact('762: cosine coefficient',2/s.pi*s.integrate(u**2*s.cos(n*u),(u,0,s.pi)),
      4*(-1)**n/n**2)
exact('765: cosine coefficient',2/s.pi*s.integrate(s.exp(u)*s.cos(2*n*u),(u,0,s.pi/2)),
      2*((-1)**n*s.exp(s.pi/2)-1)/(s.pi*(4*n**2+1)))
exact('766: sine coefficient',
      (2*s.integrate(s.sin(n*u),(u,-s.pi,0))
       +s.integrate(u*s.sin(n*u),(u,0,s.pi)))/s.pi,
      (2*((-1)**n-1)-s.pi*(-1)**n)/(s.pi*n))
exact('767: sine coefficient',
      2/s.pi*(s.integrate(u*s.sin(n*u),(u,0,s.pi/2))
       +s.integrate((s.pi-u)*s.sin(n*u),(u,s.pi/2,s.pi))),
      4*s.sin(n*s.pi/2)/(s.pi*n**2))
exact('769: cosine coefficient',2/s.pi*s.integrate(u*s.cos(n*u),(u,0,s.pi/2)),
      s.sin(n*s.pi/2)/n+2*(s.cos(n*s.pi/2)-1)/(s.pi*n**2))
exact('772: cosine coefficient',s.integrate(u*s.cos(n*s.pi*u/2),(u,0,2)),
      4*((-1)**n-1)/(n*s.pi)**2)
exact('774: normalized cosine coefficient',
      s.integrate(s.cosh(u)*s.cos(n*u),(u,0,s.pi))/s.sinh(s.pi),(-1)**n/(1+n**2))
exact('775: smoothing multiplier',s.integrate(s.cos(n*u),(u,-a,a))/(2*a),s.sin(n*a)/(n*a))
exact('776: Parseval normalization for 1+2 cos(x)+3 sin(2x)',
      s.integrate((1+2*s.cos(u)+3*s.sin(2*u))**2,(u,-s.pi,s.pi))/s.pi,
      s.Rational(2)**2/2+2**2+3**2)

report = {
    'scope': 'Chapters 6 and 7, selected identities and boundary values',
    'check_count': len(checks),
    'checks': checks,
}
Path(__file__).with_name('math-check-ch06-ch07.json').write_text(
    json.dumps(report,ensure_ascii=False,indent=2)+'\n', encoding='utf-8')
print(f'PASS: {len(checks)} exact chapter-six and chapter-seven checks')
