"""Batch-32 exact and numerical regression tests for translated difference equations.

Source anchors: Elaydi §2.1, Mickens §§2.3–2.4, §§7.5, 9.3.
Passing this suite is not a proof that every result or exercise is correct.
"""
from fractions import Fraction as Q
from math import comb, gamma, isclose, log, sqrt
import unittest


def bernoulli(n, k):
    """Mickens §2.3, Bernoulli polynomials B_0 to B_8."""
    if n == 0: return Q(1)
    if n == 1: return k-Q(1,2)
    if n == 2: return k**2-k+Q(1,6)
    if n == 3: return k**3-Q(3,2)*k**2+Q(1,2)*k
    if n == 4: return k**4-2*k**3+k**2-Q(1,30)
    if n == 5: return k**5-Q(5,2)*k**4+Q(5,3)*k**3-Q(1,6)*k
    if n == 6: return k**6-3*k**5+Q(5,2)*k**4-Q(1,2)*k**2+Q(1,42)
    if n == 7: return k**7-Q(7,2)*k**6+Q(7,2)*k**5-Q(7,6)*k**3+Q(1,6)*k
    if n == 8: return k**8-4*k**7+Q(14,3)*k**6-Q(7,3)*k**4+Q(2,3)*k**2-Q(1,30)
    raise ValueError("Only 0 <= n <= 8 covered")


def logistic(mu, x):
    return mu*x*(1-x)


def exact_mm(a, b, x0, t):
    """Unique positive root of ln(x/x0)+b(x-x0)=-a*t, by bisection."""
    if t == 0:
        return x0
    lo, hi = 0.0, x0
    for _ in range(100):
        mid = (lo+hi)/2
        if log(mid/x0)+b*(mid-x0) < -a*t:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


class MickensFormulaTests(unittest.TestCase):
    def test_bernoulli_difference_2_55(self):
        for n in range(9):
            for k in range(-6,11):
                x = Q(k)
                self.assertEqual(bernoulli(n,x+1)-bernoulli(n,x),
                                 Q(n)*x**(n-1) if n else Q(0))

    def test_bernoulli_power_conversion_2_61(self):
        for n in range(9):
            for k in range(-6,11):
                x = Q(k)
                rhs = sum(comb(n+1,i)*bernoulli(i,x) for i in range(n+1))/Q(n+1)
                self.assertEqual(x**n,rhs)

    def test_polynomial_particular_solution_2_64(self):
        y = lambda k: Q(1,2)*k**4-k**3+Q(3,2)*k
        for k in range(-6,100):
            self.assertEqual(y(k+1)-y(k),1-k+2*k**3)

    def test_variable_coefficient_gamma_2_72(self):
        alphas=(.25,.5)
        beta=.75
        c=1.4
        y=lambda k:c**k*gamma(k-alphas[0])*gamma(k-alphas[1])/gamma(k-beta)
        for k in range(2,11):
            r=c*(k-alphas[0])*(k-alphas[1])/(k-beta)
            self.assertTrue(isclose(y(k+1),r*y(k),rel_tol=2e-12))

    def test_logistic_2cycle_7_289_to_7_290(self):
        for mu in (3.1,3.2,3.4,3.5,3.8,4.0):
            fixed=(mu-1)/mu
            self.assertTrue(isclose(logistic(mu,fixed),fixed,abs_tol=1e-12))
            d=sqrt(mu*mu-2*mu-3)
            u=(mu+1+d)/(2*mu)
            v=(mu+1-d)/(2*mu)
            self.assertTrue(isclose(logistic(mu,u),v,abs_tol=1e-12))
            self.assertTrue(isclose(logistic(mu,v),u,abs_tol=1e-12))
            multiplier=mu*(1-2*u)*mu*(1-2*v)
            self.assertTrue(isclose(multiplier,4+2*mu-mu**2,abs_tol=1e-12))
            self.assertEqual(abs(multiplier)<1,3<mu<1+sqrt(6))

    def test_critical_double_iterate_mu3(self):
        for u in (Q(-1,20),Q(-1,100),Q(0),Q(1,100),Q(1,20)):
            x=Q(2,3)+u
            y=3*x*(1-x)
            self.assertEqual(3*y*(1-y)-Q(2,3),u-18*u**3-27*u**4)

    def test_exact_michaelis_menten_9_70_to_9_78(self):
        for a,b,x0,h in ((.7,.4,1.3,.1),(.2,1.2,3.,.25),(1.5,.1,.8,.05)):
            x=x0
            for _ in range(8):
                y=exact_mm(a,b,x,h)
                self.assertLess(y,x)
                self.assertGreater(y,0)
                self.assertTrue(isclose(log(y/x)+b*(y-x),-a*h,abs_tol=1e-12))
                x=y
            self.assertTrue(isclose(x,exact_mm(a,b,x0,8*h),rel_tol=2e-12))

    def test_logistic_nsfd_positive_equilibria(self):
        for h in (.01,.1,.5,1.,3.):
            for x in (0.,.01,.5,1.,3.):
                nxt=(1+h)*x/(1+h*x)
                self.assertGreaterEqual(nxt,0)
                if 0<x<1: self.assertLess(x,nxt)
                if x>1: self.assertLess(nxt,x)
            self.assertEqual((1+h)*0/(1+h*0),0)
            self.assertEqual((1+h)*1/(1+h*1),1)


class ElaydiFormulaTests(unittest.TestCase):
    def test_forward_difference_binomial_2_1_1(self):
        for power in range(8):
            for order in range(7):
                for n in range(-3,7):
                    values=[Q((n+i)**power) for i in range(order+1)]
                    for _ in range(order):
                        values=[values[i+1]-values[i] for i in range(len(values)-1)]
                    formula=sum((-1)**i*comb(order,i)*(n+order-i)**power
                                for i in range(order+1))
                    self.assertEqual(values[0],formula)


if __name__ == "__main__":
    unittest.main()
