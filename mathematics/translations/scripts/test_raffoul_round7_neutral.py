#!/usr/bin/env python3
"""Raffoul source-checked Chapter6/7 QA: neutral equation, Example7.3, Ex6.6.
Focused math regression, not whole-book acceptance.
"""
import math
import unittest
from fractions import Fraction as F
from math import factorial


def c(t):
    return F(2 ** (t + 1), 8 * factorial(t + 1))


def v(t):
    return F(1, 3 * (t + 1))


def F66(x, y):
    return (y * (.5 + x * x), 2 * x * (1 - y * y))


class StrictRound7(unittest.TestCase):
    def test_example73_exact_cancellation(self):
        for n in range(15):
            x0, x1 = F(n + 2, 27), F(3 - n, 37)
            self.assertEqual(c(n)*x0+c(n)*(x1-x0), c(n)*x1)

    def test_example73_source_1_over_6_bound_false_at_t1(self):
        self.assertEqual(v(0), F(1,3))
        self.assertGreater(v(0), F(1,6))

    def test_example73_correct_kernels_through_100(self):
        S=T=F(0)
        for t in range(101):
            if t:
                n=t-1
                S=v(n)*(1+S)
                T=v(n)*(c(n-1)+T)
            self.assertLessEqual(S,F(1,3))
            self.assertLessEqual(T,F(1,12))
            self.assertLessEqual(c(t-1)+S+T,F(2,3))

    def test_example73_kernel_bound_at_t1_is_5_over_8(self):
        self.assertEqual(c(0)+v(0)+c(-1)*v(0),F(5,8))
        self.assertGreater(F(5,8),F(1,2))

    def test_example73_product_start_empty_is_one(self):
        self.assertEqual(math.prod([]),1)
        self.assertNotEqual(F(1),F(1,3))

    def test_example73_decay_uniform_all_start_times(self):
        for t0 in (0,1,8,27):
            history={t0-2:F(-2,7),t0-1:F(3,5),t0:F(1,3)}
            H=max(map(abs,history.values()))
            for t in range(t0,t0+32):
                history[t+1]=c(t)*history[t-1]
                k=t+1-t0
                self.assertLessEqual(abs(history[t+1]),H*F(1,2)**k)
                self.assertLessEqual(abs(history[t+1]),H*F(1,4)**((k+1)//2))

    def test_example73_even_odd_products(self):
        history={-2:F(5),-1:F(-3),0:F(7)}
        for t in range(21):history[t+1]=c(t)*history[t-1]
        for m in range(11):
            self.assertEqual(history[2*m],history[0]*math.prod(c(2*j+1) for j in range(m)))
            self.assertEqual(history[2*m+1],history[-1]*math.prod(c(2*j) for j in range(m+1)))

    def test_66_exact_two_step_formula(self):
        for x,y in ((.1,.01),(.2,.01),(-.1,-.02),(.15,.02)):
            xx,yy=F66(*F66(x,y))
            expectedx=x*(1-y*y)*(1+2*y*y*(.5+x*x)**2)
            expectedy=y*(1+2*x*x)*(1-4*x*x*(1-y*y)**2)
            self.assertAlmostEqual(xx,expectedx,places=13)
            self.assertAlmostEqual(yy,expectedy,places=13)

    def test_66_wedge_nonaxis_converges_nonzero_cycle(self):
        for u in (.09,.13,.2,.25):
            x,y=u,u/9
            q=1-u*u/4
            for n in range(1200):
                self.assertGreaterEqual(x,3*u/4-1e-11)
                self.assertLessEqual(abs(y),q**n*u/9+1e-10)
                nx,ny=F66(*F66(x,y))
                self.assertLessEqual(nx,x+1e-12)
                self.assertLessEqual(abs(ny),abs(y)+1e-12)
                x,y=nx,ny
            self.assertGreater(x,0)
            self.assertLess(abs(y),u/9)

    def test_66_open_wedge_energy_negative(self):
        for x,y in ((.15,.008),(-.2,.01),(.21,-.02)):
            X,Y=F66(x,y)
            V=lambda x,y:4*x*x+y*y
            self.assertAlmostEqual(V(X,Y)-V(x,y),4*x*x*y*y*(x*x+y*y-1))

    def test_66_axis_cycles(self):
        for u in (.01,.04,-.12):
            self.assertEqual(F66(*F66(u,0)),(u,0))

    def test_neutral_variable_delay_correction_one_step(self):
        # Source Section 7.2.3: g0=1, g1=2. c=1, a=b=0.
        x={-2:F(0),-1:F(0),0:F(1),1:F(1)}
        v0=F(1,2)
        J0=x[1-1]-x[1-2]
        phi0=1-v0
        old_formula=(x[0]-x[-1])*v0+x[1-2]+(-v0*x[0])+(-phi0*x[-1])
        self.assertEqual(old_formula,0)
        self.assertEqual(J0,1)
        self.assertEqual(old_formula+J0,x[1])

    def test_neutral_constant_delay_J_vanishes(self):
        vals={k:F(k*k+1) for k in range(-5,8)}
        for n in range(0,5):
            g=2
            J=vals[n+1-g]-vals[n+1-g]
            self.assertEqual(J,0)


if __name__=='__main__':
    unittest.main(verbosity=2)
