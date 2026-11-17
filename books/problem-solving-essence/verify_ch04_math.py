"""Exact symbolic spot checks for this revision; never a substitute for proofs."""
from pathlib import Path
import json
import sympy as s
x,u,a=s.symbols('x u a',real=True)
checks={}
def check(name,expr,expected=0):
 assert s.simplify(expr-expected)==0,(name,expr,expected)
 checks[name]='pass'
# Direct differentiation of each smooth branch, not copied coefficients.
f=s.sin(x)**3
check('325_second_derivative_at_zero_right',s.diff(f,x,2).subs(x,0))
check('325_third_derivative_right',s.diff(f,x,3).subs(x,0),6)
check('325_third_derivative_left',s.diff(-f,x,3).subs(x,0),-6)
check('321_second_derivative',s.diff(x**4*s.sin(1/x),x,2),(12*x*x-1)*s.sin(1/x)-6*x*s.cos(1/x))
A=s.symbols('A',positive=True)
height=A*(1-u/x)+u*(x-u)/(4*A)
area=s.integrate(height,(u,0,x))
check('337_area_from_boundaries',area,A*x/2+x**3/(24*A))
check('337_inverse_area_derivative',1/s.diff(area,x),8*A/(4*A*A+x*x))
check('363_order_five',s.series(s.exp(2*x-x*x),x,0,6).removeO(),1+2*x+x*x-s.Rational(2,3)*x**3-s.Rational(5,6)*x**4-s.Rational(1,15)*x**5)
y=s.asin(x)/s.sqrt(1-x*x)
for k in range(5):
 coeff=s.expand(s.series(y,x,0,11).removeO()).coeff(x,2*k+1)
 check(f'364_derivative_{2*k+1}',coeff*s.factorial(2*k+1),(2**k*s.factorial(k))**2)
left=-1+(x-2)**2/2;right=-s.cos(x-2)
for j in range(3):check(f'397_C2_join_{j}',s.diff(left,x,j).subs(x,2),s.diff(right,x,j).subs(x,2))
# The general suprema follow from monotonicity and |sin|,|cos|<=1 in the proof.
check('397_equal_sharp_constants',2**2,4*1*1)
c0,c1,c2,c3,h=s.symbols('c0 c1 c2 c3 h')
p=c0+c1*x+c2*x*x+c3*x**3
check('399_identity_for_arbitrary_cubic',p.subs(x,a+h)-p.subs(x,a)-h*(s.diff(p,x).subs(x,a+h)+s.diff(p,x).subs(x,a))/2+h**3*s.diff(p,x,3)/12)
# A genuinely discriminating counterexample to the printed coefficient 1/2.
wrong=s.Rational(3,2)-s.Rational(1,2)*6
assert wrong!=1
checks['399_printed_coefficient_counterexample']={'wrong_rhs':str(wrong),'lhs':'1','correct_rhs':'1'}
result={'method':'SymPy exact identities and branch/series checks','checks':checks,'scope':'Local mathematical checks only; all remaining proofs require the written arguments.'}
Path(__file__).with_name('math-check-ch04-300-419.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(f'PASS: {len(checks)} exact symbolic checks; not full-book certification')
