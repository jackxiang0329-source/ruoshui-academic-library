#!/usr/bin/env python3
"""Exact arithmetic regression checks for Raffoul Ch1–2 Chinese QA solutions.

Source: user-provided original PDF physical pp27–57, 83–86, 93–94.
Run: python -m unittest -v scripts/test_raffoul_ch1_ch2.py
32 local unittest methods passed on 2026-11-22; this is not whole-book QA.
"""
from fractions import Fraction as Q
from math import comb, factorial, isclose, sqrt
import unittest

def falling(n, k):
    y = 1
    for j in range(k): y *= n - j
    return y

def diff(f, n):
    return f(n + 1) - f(n)

def diff2(f, n):
    return f(n + 2) - 2*f(n + 1) + f(n)

class SourceGroundedCh1Ch2QA(unittest.TestCase):
    def test_101_general_solution(self):
        x = lambda n: Q(3,2)*(-1)**n-Q(7,5)*4**n-Q(5,6)
        for n in range(15):
            self.assertEqual(x(n+2)-3*x(n+1)-4*x(n), 5)

    def test_103_repeated_characteristic_root(self):
        for f in [lambda n:2**n,lambda n:n*2**n,lambda n:3**n]:
            for n in range(9):
                self.assertEqual(f(n+3)-7*f(n+2)+16*f(n+1)-12*f(n),0)

    def test_105_gamma_integral(self):
        self.assertEqual(Q(factorial(6),5**7),Q(720,78125))

    def test_110_generalized_factorials(self):
        self.assertEqual(falling(5,3),60)
        self.assertEqual(Q(1,(-6)*(-5)),Q(1,30))
        self.assertEqual(Q(105,16*factorial(8)),Q(1,6144))

    def test_112_stirling_expansion(self):
        for n in range(-5,14):
            self.assertEqual(n**4,falling(n,4)+6*falling(n,3)+7*falling(n,2)+n)

    def test_113_mixed_stirling(self):
        for n in range(-5,14):
            self.assertEqual(3*n**3-3*n+1,3*falling(n,3)+9*falling(n,2)+1)

    def test_114_product_rule(self):
        x=lambda j:Q(j*j+3); y=lambda j:Q(2*j-5)
        for n in range(-3,12):
            self.assertEqual(diff(lambda k:x(k)*y(k),n),
               x(n)*diff(y,n)+y(n)*diff(x,n)+diff(x,n)*diff(y,n))

    def test_116_d_rational_difference(self):
        f=lambda j:Q(j+1,(j-2)*(j-3))
        for n in range(-6,11):
            if n not in (1,2,3):
                self.assertEqual(diff(f,n),
                  Q(-(n+5),(n-1)*(n-2)*(n-3)))

    def test_117_falling_particular(self):
        x=lambda n:Q(1,3)*falling(n,4)
        for n in range(16):
            self.assertEqual(diff2(x,n),4*n*(n-1))

    def test_121_hockey_stick(self):
        for m in range(10):
            for n in range(10):
                self.assertEqual(sum(comb(m+k,k) for k in range(n+1)),
                                 comb(m+n+1,n))

    def test_125_134_double_antidifference(self):
        x=lambda n:Q(falling(n,5),20)
        for n in range(16):
            self.assertEqual(diff2(x,n),falling(n,3))

    def test_127_falling_sum(self):
        for n in range(1,20):
            self.assertEqual(sum(falling(k,3) for k in range(1,n+1)),
                             Q(falling(n+1,4),4))

    def test_129_weighted_geometric(self):
        a=Q(2,3)
        for n in range(1,21):
            lhs=sum((2*k+1)*a**k for k in range(n))
            rhs=(1+a-(2*n+1)*a**n+(2*n-1)*a**(n+1))/(1-a)**2
            self.assertEqual(lhs,rhs)

    def test_130_quartic_antidifference(self):
        p=lambda k:Q(32*k**4-352*k**3+1432*k**2-2612*k+1875,128)
        for k in range(20):
            self.assertEqual(5*p(k+1)-p(k),falling(k,4))

    def test_131_telescoping_rational(self):
        lhs=sum(Q(1,factorial(k+5)//factorial(k)) for k in range(1,7))
        self.assertEqual(lhs,Q(13,6336))

    def test_132_binomial_product(self):
        c=lambda k,m:comb(k,m) if k>=m else 0
        for k in range(25):
            self.assertEqual(c(k,6)*c(k,2),
               28*c(k,8)+42*c(k,7)+15*c(k,6))

    def test_133_binomial_product(self):
        c=lambda k,m:comb(k,m) if k>=m else 0
        for k in range(25):
            self.assertEqual(c(k,5)*c(k,3),
               56*c(k,8)+105*c(k,7)+60*c(k,6)+10*c(k,5))

    def test_135_exponential_difference(self):
        x=lambda n:Q(4*n+8,2**n)
        for n in range(19):
            self.assertEqual(diff2(x,n),Q(n,2**n))

    def test_204_compounding(self):
        self.assertTrue(isclose(1000*(1+0.03/12)**60,
                                1161.616781555274,abs_tol=1e-7))

    def test_206_end_month_deposits(self):
        a=Q(1000);q=Q(401,400)
        for _ in range(60):a=q*a+10
        self.assertEqual(a,1000*q**60+10*(q**60-1)/(q-1))

    def test_207_cooling(self):
        q=2**(-1/4);t0=5+50/q
        self.assertTrue(isclose(5+(t0-5)*q,55,abs_tol=1e-12))
        self.assertTrue(isclose(5+(t0-5)*q**5,30,abs_tol=1e-12))

    def test_208_tea(self):
        q=Q(19,20)
        self.assertEqual(80+100*q,175)
        self.assertTrue(isclose(float(80+100*q**20),
                   115.8485922408542,abs_tol=1e-9))

    def test_209_r3_two_step_local_attraction(self):
        f=lambda y:-y-3*y*y
        for y in [Q(1,100),Q(-1,100),Q(1,30),Q(-1,30)]:
            self.assertEqual(f(f(y)),y-18*y**3-27*y**4)
            self.assertLess(abs(f(f(y))),abs(y))

    def test_211_apple_market(self):
        p=lambda n:Q(5)+Q(-4,5)**n
        self.assertEqual(p(0),6)
        for n in range(1,20):
            self.assertEqual(4*p(n-1)-10,-5*p(n)+35)

    def test_212_reformed_logistic_three_cases(self):
        data=[(100,Q(11,10),500,Q(1,4400),Q(39,44)),
              (1000,Q(31,10),6000,Q(21,155000),Q(29,155)),
              (1000,Q(17,5),6000,Q(3,21250),Q(13,85))]
        for n1,r1,n2,c,d in data:
            self.assertEqual(1/(c*n1+d),r1)
            self.assertEqual(1/(c*n2+d),1)
            self.assertEqual(n2/(c*n2+d),n2)

    def test_213_reformed_logistic_closed_solution(self):
        c,d,y0=Q(1,4400),Q(39,44),Q(1,100)
        x=lambda n:(1-d)/((y0*(1-d)-c)*d**n+c)
        self.assertEqual(x(0),1/y0)
        for n in range(20):
            self.assertEqual(x(n+1),x(n)/(c*x(n)+d))

    def test_214_cycle_product(self):
        r=Q(16,5)
        discriminant=float((r+1)*(r-3))
        xp=float((r+1)/(2*r))+sqrt(discriminant)/float(2*r)
        xm=float((r+1)/(2*r))-sqrt(discriminant)/float(2*r)
        g=lambda x:float(r)*x*(1-x)
        self.assertTrue(isclose(g(xp),xm,abs_tol=1e-12))
        self.assertTrue(isclose(g(xm),xp,abs_tol=1e-12))
        self.assertTrue(isclose(float(4+2*r-r*r),
           (float(r)*(1-2*xp))*(float(r)*(1-2*xm)),abs_tol=1e-12))

    def test_215_logistic_quotient(self):
        r=Q(16,5);g=lambda t:r*t*(1-t)
        for x in [Q(1,7),Q(1,3),Q(2,5)]:
            if g(x)!=x:
                self.assertEqual((g(g(x))-x)/(g(x)-x),
                    r*r*x*x-r*(r+1)*x+(r+1))

    def test_217_first_order_param_variation(self):
        a,b,x0=Q(3,4),Q(2,3),Q(-1,4)
        x=lambda n:a**n*x0+b*(1-a**n)/(1-a)
        for n in range(15):self.assertEqual(x(n+1),a*x(n)+b)

    def test_219a_219c_219d_219e_219f(self):
        x=lambda n:6*2**n-n-1
        for n in range(10):self.assertEqual(x(n+1),2*x(n)+n)
        z=lambda n:Q(34,3)*4**(n-2)-Q(7,3)
        self.assertEqual(z(2),9)
        for n in range(2,10):self.assertEqual(z(n+1),4*z(n)+7)
        for n in range(10):
            self.assertEqual(Q(1,factorial(n+1)),
                 Q(1,factorial(n))/(n+1))
        e=lambda n:(-1)**n*comb(4,n) if n<=4 else 0
        for n in range(15):
            self.assertEqual(e(n+1),Q(n-4,n+1)*e(n))
        f=lambda n:factorial(n)*2**n
        for n in range(15):
            self.assertEqual(f(n+1),
                       (n+1)*f(n)+2**n*factorial(n+1))

    def test_219g_219h(self):
        x=Q(1)
        for n in range(1,13):
            expected=2**(n*(n-1)//2)*(1+
                 sum(Q(falling(k,3),2**(k*(k+1)//2)) for k in range(1,n)))
            self.assertEqual(x,expected)
            x=2**n*x+falling(n,3)
        y=Q(1)
        for n in range(1,13):
            expected=factorial(n-1)*(1+
               sum(Q(falling(k,3),factorial(k)) for k in range(1,n)))
            self.assertEqual(y,expected)
            y=n*y+falling(n,3)

    def test_220_riccati_closed_form(self):
        y0=Q(2,7);y=y0
        for n in range(15):
            self.assertEqual(y,y0/(1+n*y0))
            y=y/(1+y)
        with self.assertRaises(ZeroDivisionError):
            _=Q(-1,2)/(1+2*Q(-1,2))

if __name__=="__main__":
    unittest.main(verbosity=2)
