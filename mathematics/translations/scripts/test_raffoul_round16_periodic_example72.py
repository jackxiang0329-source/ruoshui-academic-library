#!/usr/bin/env python3
"""Raffoul §7.2 Example 7.2: independent exact two-period dynamics audit.

This mathematical audit does not certify the source English PDF (Q1).
No third-party dependencies are required.
"""
from fractions import Fraction as Q
from math import sqrt
from pathlib import Path
import unittest

CHAPTER=Path(__file__).resolve().parents[1]/"books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-722.tex"


def even_step(x,k):
    return k*x/(1+x*x)

def odd_step(y,k):
    return 2*y+k*y/(1+y*y)

def period_return(x,k):
    return odd_step(even_step(x,k),k)

def ratio_H(z,k):
    return 2*k/(1+z)+k*k*(1+z)/((1+z)**2+k*k*z)

def ratio_derivative(z,k):
    return -2*k/(1+z)**2-k*k*((1+z)**2+k*k)/(((1+z)**2+k*k*z)**2)

def find_root(k):
    lo,hi=0.,1.
    while ratio_H(hi,k)>1:
        hi*=2
    for _ in range(100):
        mid=(lo+hi)/2
        if ratio_H(mid,k)>1:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2


class RaffoulRound16PeriodicExample72(unittest.TestCase):
    def test_01_even_map_is_odd(self):
        for x in (Q(-2),Q(-1,2),Q(0),Q(2,3)):
            self.assertEqual(even_step(-x,Q(1,2)),-even_step(x,Q(1,2)))

    def test_02_odd_map_is_odd(self):
        for y in (Q(-2),Q(-1,2),Q(0),Q(2,3)):
            self.assertEqual(odd_step(-y,Q(1,2)),-odd_step(y,Q(1,2)))

    def test_03_return_map_is_odd(self):
        for x in (Q(-2),Q(-1,2),Q(0),Q(2,3)):
            self.assertEqual(period_return(-x,Q(1,2)),-period_return(x,Q(1,2)))

    def test_04_exact_return_ratio(self):
        for k in (Q(1,4),Q(1,2),Q(3,2)):
            for x in (Q(-5,4),Q(-1,5),Q(1,10),Q(2,3),Q(3)):
                self.assertEqual(period_return(x,k)/x,ratio_H(x*x,k))

    def test_05_derivative_formula_is_negative(self):
        for k in (Q(1,10),Q(1,2),Q(1),Q(3)):
            for z in (Q(0),Q(1,12),Q(1),Q(50)):
                self.assertLess(ratio_derivative(z,k),0)

    def test_06_critical_parameter(self):
        kc=sqrt(2)-1
        self.assertAlmostEqual(kc*(2+kc),1,places=14)

    def test_07_ratio_at_origin(self):
        for k in (Q(1,4),Q(1,2),Q(1),Q(4)):
            self.assertEqual(ratio_H(Q(0),k),k*(2+k))

    def test_08_tail_ratio_goes_small(self):
        for k in (.25,.5,1.0,3.0):
            self.assertLess(ratio_H(10**7,k),0.00001)

    def test_09_ratio_strictly_decreases(self):
        for k in (.2,.5,1.,3.):
            vals=[ratio_H(j/10,k) for j in range(301)]
            self.assertTrue(all(vals[j]>vals[j+1] for j in range(len(vals)-1)))

    def test_10_subcritical_two_step_bound_exact(self):
        k=Q(1,4)
        q=k*(2+k)
        self.assertLess(q,1)
        for x in (Q(-2),Q(-1),Q(-1,4),Q(0),Q(1,3),Q(5)):
            self.assertLessEqual(abs(period_return(x,k)),q*abs(x))

    def test_11_subcritical_orbits_decay(self):
        k=.25
        for x0 in (-10.,-1.,-.15,.01,.75,5.):
            x=x0
            for _ in range(70):x=period_return(x,k)
            self.assertLess(abs(x),1e-12)

    def test_12_exact_two_step_from_even_and_odd(self):
        k=Q(1,2)
        for x in (Q(-2,3),Q(-1),Q(1,4),Q(2)):
            y=even_step(x,k)
            self.assertEqual(odd_step(y,k),period_return(x,k))

    def test_13_critical_all_nonzero_return_ratios_less_than_one(self):
        k=sqrt(2)-1
        for z in (1e-6,.01,.1,1.,3.,100.):
            self.assertLess(ratio_H(z,k),1)

    def test_14_critical_orbit_is_attracted_but_slow(self):
        k=sqrt(2)-1
        x=.4
        for _ in range(1000):
            nx=period_return(x,k)
            self.assertLess(abs(nx),abs(x))
            x=nx
        self.assertLess(abs(x),.04)

    def test_15_supercritical_zero_is_expanding(self):
        for k in (.5,.8,2.):
            self.assertGreater(k*(2+k),1)
            self.assertGreater(ratio_H(1e-6,k),1)

    def test_16_supercritical_positive_root_unique_by_monotonicity(self):
        for k in (.5,1.,2.):
            z=find_root(k)
            self.assertGreater(z,0)
            self.assertAlmostEqual(ratio_H(z,k),1,places=12)
            self.assertGreater(ratio_H(z/2,k),1)
            self.assertLess(ratio_H(z*2,k),1)

    def test_17_two_nonzero_periodic_solutions(self):
        for k in (.5,1.,2.):
            root=sqrt(find_root(k))
            for x in (-root,root):
                y=even_step(x,k)
                self.assertNotAlmostEqual(x,y,places=10)
                self.assertAlmostEqual(odd_step(y,k),x,places=12)

    def test_18_formal_TeX_contains_exact_threshold_and_monotone_ratio(self):
        s=CHAPTER.read_text(encoding="utf-8")
        self.assertIn(r"k_c=\sqrt2-1",s)
        self.assertIn(r"H_k'(z)",s)
        self.assertIn("两个额外的非零二周期解",s)
        # Prevent a previous malformed \end{example> from silently breaking TeX.
        self.assertNotIn(r"\end{example>",s)
        self.assertEqual(s.count(r"\begin{example}"),s.count(r"\end{example}"))
        self.assertEqual(s.count("{"),s.count("}"))


if __name__=="__main__":
    unittest.main(verbosity=2)
