#!/usr/bin/env python3
"""Raffoul original Example5.17: exact discrete Lyapunov identity and AS."""
import unittest
from fractions import Fraction as Q
from math import hypot

def step(x,y):
    k=1-x*x
    return k*y,k*x

def energy(x,y):
    return x*x+y*y

class TestExample517Round14(unittest.TestCase):
    def test_01_origin_fixed(self):
        self.assertEqual(step(Q(0),Q(0)),(0,0))

    def test_02_jacobian_at_origin_swaps_axes(self):
        h=Q(1,10**4)
        self.assertEqual(step(h,0),(0,h*(1-h*h)))
        self.assertEqual(step(0,h),(h,0))

    def test_03_eigenvalues_pm_one(self):
        A=((0,1),(1,0))
        self.assertEqual(A[0][0]+A[1][1],0)
        self.assertEqual(A[0][0]*A[1][1]-A[0][1]*A[1][0],-1)

    def test_04_exact_energy_identity(self):
        for x in (Q(-2,3),Q(-1,4),Q(0),Q(1,7),Q(3,4)):
            for y in (Q(-2,3),Q(0),Q(2,5)):
                xx,yy=step(x,y)
                self.assertEqual(energy(xx,yy),(1-x*x)**2*energy(x,y))

    def test_05_exact_dissipation_identity(self):
        for x in (Q(-2,3),Q(-1,4),Q(0),Q(1,7),Q(3,4)):
            for y in (Q(-2,3),Q(0),Q(2,5)):
                xx,yy=step(x,y)
                self.assertEqual(energy(x,y)-energy(xx,yy),(2*x*x-x**4)*energy(x,y))

    def test_06_dissipation_nonnegative_inside_unit_ball(self):
        for x,y in ((Q(1,3),Q(1,5)),(Q(-2,5),Q(3,7)),(Q(0),Q(1,2))):
            self.assertLess(energy(x,y),1)
            self.assertLessEqual(energy(*step(x,y)),energy(x,y))

    def test_07_strict_dissipation_if_x_nonzero(self):
        x,y=Q(1,3),Q(1,4)
        self.assertLess(energy(*step(x,y)),energy(x,y))

    def test_08_two_step_strict_if_x_zero_y_nonzero(self):
        x,y=Q(0),Q(2,5)
        x1,y1=step(x,y)
        x2,y2=step(x1,y1)
        self.assertEqual(energy(x1,y1),energy(x,y))
        self.assertLess(energy(x2,y2),energy(x1,y1))

    def test_09_first_axis_is_not_invariant(self):
        self.assertEqual(step(Q(1,2),Q(0)),(0,Q(3,8)))

    def test_10_second_axis_is_not_invariant(self):
        self.assertEqual(step(Q(0),Q(1,2)),(Q(1,2),0))

    def test_11_multiple_nearby_orbits_contract(self):
        for xx,yy in ((.2,.3),(0.,.4),(.4,0.),(-.3,.3),(.7,-.2)):
            x,y=xx,yy
            V=energy(x,y)
            self.assertLess(V,1)
            for _ in range(350):
                x,y=step(x,y)
                newV=energy(x,y)
                self.assertLessEqual(newV,V+1e-14)
                V=newV

    def test_12_asymptotic_numeric_illustration(self):
        for x,y in ((.2,.3),(0.,.4),(.4,0.),(-.3,.3),(.7,-.2)):
            for _ in range(3000):
                x,y=step(x,y)
            self.assertLess(hypot(x,y),.025)

if __name__=="__main__":
    unittest.main(verbosity=2)
