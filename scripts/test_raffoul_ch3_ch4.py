#!/usr/bin/env python3
"""Exact and convergent numerical QA for Raffoul Z-transform / matrix exercises.

Original PDF physical pp170--171, 179--183, 239, 263--267.
Necessary regression checks; not a whole-book proof or XeLaTeX validation.
Run: python -m unittest -v scripts/test_raffoul_ch3_ch4.py
"""
from fractions import Fraction as Q
from math import cos, sin, pi, isclose, comb
import unittest


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, x):
    return [sum(a[i][k] * x[k] for k in range(len(x)))
            for i in range(len(a))]


def mi(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mpow(a, n):
    v = mi(len(a))
    for _ in range(n):
        v = mm(v, a)
    return v


def falling(n, k):
    p = 1
    for j in range(k):
        p *= n - j
    return p


class Chapter3SourceQA(unittest.TestCase):
    def test_305_weighted_n_square_z(self):
        a,z = Q(2),Q(5)
        exact = (a*z*z+a*a*z)/(z-a)**3
        partial = sum((Q(n*n)*a**n/z**n for n in range(180)),Q(0))
        self.assertLess(abs(float(partial-exact)),1e-12)

    def test_306_exp_trig_z(self):
        a,z,theta=2.,5.,pi/3
        c,s=cos(theta),sin(theta)
        den=z*z-2*a*c*z+a*a
        cs=sum((a/z)**n*cos(n*theta) for n in range(160))
        ss=sum((a/z)**n*sin(n*theta) for n in range(160))
        self.assertTrue(isclose(cs,z*(z-a*c)/den,abs_tol=1e-11))
        self.assertTrue(isclose(ss,a*z*s/den,abs_tol=1e-11))

    def test_307_n_trig_z(self):
        z,theta=3.,pi/4
        c,s=cos(theta),sin(theta)
        den=z*z-2*c*z+1
        nc=sum(n*z**(-n)*cos(n*theta) for n in range(120))
        ns=sum(n*z**(-n)*sin(n*theta) for n in range(120))
        self.assertTrue(isclose(nc,z*(c*(z*z+1)-2*z)/den**2,abs_tol=1e-11))
        self.assertTrue(isclose(ns,z*(z*z-1)*s/den**2,abs_tol=1e-11))

    def test_308_right_shift_negative_history(self):
        z,k=Q(3),2
        def x(n): return n*n+2
        lhs=sum(Q(x(n-k),z**n) for n in range(90))
        base=sum(Q(x(n),z**n) for n in range(90))
        rhs=(base+sum(x(j)*z**(-j) for j in range(-k,0)) / z**k
        self.assertLess(abs(float(lhs-rhs)),1e-30)

    def test_309a_quartic_z(self):
        z=Q(3)
        lhs=sum((Q(n*n*(n+1),z**n) for n in range(110)),Q(0))
        rhs=2*z*z*(z+2)/(z-1)**4
        self.assertLess(abs(float(lhs-rhs)),1e-20)

    def test_309b_weighted_sin(self):
        z,theta=5.,pi/3
        c,s=cos(theta),sin(theta)
        lhs=sum(n*(n+1)*(2./z)**n*sin(n*theta) for n in range(180))
        rhs=4*z*z*s*(z**3-12*z+16*c)/(z*z-4*c*z+4)**3
        self.assertTrue(isclose(lhs,rhs,abs_tol=1e-11))

    def test_310_falling_factorial_z(self):
        z=Q(4)
        for k in range(0,5):
            from math import factorial
            lhs=sum((Q(falling(n,k),z**n) for n in range(90)),Q(0))
            rhs=Q(factorial(k))*z/(z-1)**(k+1)
            self.assertLess(abs(float(lhs-rhs)),1e-20)

    def test_312_z_shift_coefficients(self):
        # A(z)=1/(z-1)+z/(z*z+1); coefficients 0,2,1,0,0,2...
        a=lambda n: (1 if n>=1 else 0)+(((-1)**((n-1)//2)) if n>=1 and n%2 else 0)
        self.assertEqual([a(n) for n in range(7)],[0,2,1,0,0,2,1])
        for z in (Q(2),Q(3)):
            A=1/(z-1)+z/(z*z+1)
            for j in (1,2,3):
                lhs=sum((Q(a(n+j),z**n) for n in range(150)),Q(0))
                rhs=z**j*(A-sum(Q(a(n),z**n) for n in range(j)))
                self.assertLess(abs(float(lhs-rhs)),1e-35)

    def test_314_growth_disallows_final_value(self):
        for n in range(1,10):
            self.assertGreater(-1+2**(n+1),0)
            self.assertGreater(Q((-1)**n,3)+Q(2*2**n,3),0)

    def test_316_317_binomial_series(self):
        z=Q(3)
        for r in range(5):
            x=sum((Q(comb(n,r),z**n) for n in range(r,125)),Q(0))
            y=z/(z-1)**(r+1)
            self.assertLess(abs(float(x-y)),1e-24)
            u=sum((Q(comb(n+r,r),z**n) for n in range(125)),Q(0))
            v=(1-z**(-1))**(-r-1)
            self.assertLess(abs(float(u-v)),1e-24)

    def test_320_periodic_transforms(self):
        z=Q(3)
        for row in ([3,2,1,0],[3],[3,1,4,1,5,9]):
            p=len(row)
            lhs=sum((Q(row[n%p],z**n) for n in range(110)),Q(0))
            rhs=sum(Q(a,z**j) for j,a in enumerate(row))/(1-z**(-p))
            self.assertLess(abs(float(lhs-rhs)),1e-24)

    def test_322_no_primitive_two_cycle(self):
        # a1=5, a3=5, a4=a2 and a(n+1)=p*a(n)+10 for n>=2
        # equations p*u+10=5, 5*p+10=u -> (p+1)^2=0
        for p in [Q(-3),Q(-2),Q(-1),Q(0),Q(1)]:
            u=5*p+10
            if p*u+10==5:
                self.assertEqual((p,u),(Q(-1),Q(5)))

    def test_323_mobius_period_three(self):
        f=lambda x:(x-3)/(x-2)
        for x in [Q(0),Q(3),Q(3,2),Q(-1)]:
            self.assertEqual(f(f(f(x))),x)


class Chapter4SourceQA(unittest.TestCase):
    def test_401_companion_row(self):
        row=[1,-6,-3,2,0]
        vals=[3,5,7,11,13]
        next_term=sum(row[i]*vals[i] for i in range(5))
        self.assertEqual(next_term-2*vals[3]+3*vals[2]+6*vals[1]-vals[0],0)

    def test_402_eigenpairs(self):
        a=[[1,3],[5,3]]
        self.assertEqual(mv(a,[1,-1]),[-2,2])
        self.assertEqual(mv(a,[3,5]),[18,30])

    def test_403_complex_eigenvalues_real_solution(self):
        a=[[1,-12,-14],[1,2,-3],[1,1,-2]]
        x0=[4,6,-7];u=[-25,7,-6];v=[29,-1,-1];w=[11,6,6]
        co=[1,0,-1,0];si=[0,1,0,-1]
        for n in range(10):
            pred=[u[i]+5**n*(co[n%4]*v[i]+si[n%4]*w[i]) for i in range(3)]
            self.assertEqual(mv(mpow(a,n),x0),pred)

    def test_404_three_distinct_real_eigenvalues(self):
        a=[[1,2,-1],[1,0,1],[4,-4,5]]
        x0=[1,0,2];v1=[1,-1,-2];v2=[2,-1,-4];v3=[-2,2,8]
        for n in range(9):
            self.assertEqual(mv(mpow(a,n),x0),
                [v1[i]+2**n*v2[i]+3**n*v3[i] for i in range(3)])

    def test_405_nilpotent_and_jordan(self):
        a=[[3,-1],[9,-3]]
        self.assertEqual(mpow(a,2),[[0,0],[0,0]])
        b=[[-1,3],[-3,5]]
        self.assertEqual(mpow(b,0),mi(2))
        for n in range(1,9):
            expect=[[2**n*int(i==j)+n*2**(n-1)*(b[i][j]-2*int(i==j))
                     for j in range(2)] for i in range(2)]
            self.assertEqual(mpow(b,n),expect)

    def test_406a_lower_triangular_repeated_eigenvalue(self):
        a=[[2,0,0],[1,2,0],[1,0,3]]
        for n in range(1,8):
            expect=[[2**n,0,0],[n*2**(n-1),2**n,0],
                    [3**n-2**n,0,3**n]]
            self.assertEqual(mpow(a,n),expect)

    def test_406b_cayley_hamilton(self):
        a=[[2,-4,2],[-2,1,2],[4,2,5]]
        for n in range(0,7):
            a3=mpow(a,n+3)
            a2=mpow(a,n+2)
            a1=mpow(a,n+1)
            a0=mpow(a,n)
            self.assertEqual(a3,[[8*a2[i][j]+3*a1[i][j]-86*a0[i][j]
                for j in range(3)] for i in range(3)])

    def test_407_eigenspace_initial_solution(self):
        a=[[-1,-2,2],[3,5,-3],[3,4,-2]]
        x0=[1,-1,1];v1=[-1,1,1];v2=[1,0,1];v3=[0,1,1]
        for n in range(8):
            expected=[(-1)**n*v1[i]+2*v2[i]-2**(n+1)*v3[i]
                      for i in range(3)]
            self.assertEqual(mv(mpow(a,n),x0),expected)

    def test_408_lower_two_by_two(self):
        a=[[2,0],[4,-2]]
        for n in range(8):
            self.assertEqual(mv(mpow(a,n),[1,-1]),
                [2**n,2**n-2*(-2)**n])

    def test_409_jordan_two_by_two(self):
        a=[[3,0],[7,3]]
        for n in range(1,8):
            self.assertEqual(mv(mpow(a,n),[-1,1]),
                [-3**n,3**n-7*n*3**(n-1)])

    def test_410_zero_and_nine_eigenvalues(self):
        a=[[8,-2,2],[-2,5,4],[2,4,5]]
        self.assertEqual(mv(mpow(a,0),[1,-1,0]),[1,-1,0])
        for n in range(1,8):
            self.assertEqual(mv(mpow(a,n),[1,-1,0]),
                [9**(n-1)*q for q in [10,-7,-2]])

    def test_411_skew_matrix_powers(self):
        for scalar in (0,2,-3):
            a=[[0,scalar],[-scalar,0]]
            for n in range(7):
                self.assertEqual(mpow(a,2*n),
                    [[(-1)**n*scalar**(2*n),0],
                     [0,(-1)**n*scalar**(2*n)]])
                self.assertEqual(mpow(a,2*n+1),
                    [[0,(-1)**n*scalar**(2*n+1)],
                     [(-1)**(n+1)*scalar**(2*n+1),0]])


class Chapter3EarlySourceQA(unittest.TestCase):
    """Source PDF pp 153--161: basic one/two-sided Z-transform boundary QA."""

    def test_301_impulse_single_sided_negative_and_zero_shifts(self):
        z=Q(7)
        for k in (-3,-1,0,1,3,6):
            finite=sum((Q(int(n==k),1)/z**n for n in range(12)),Q(0))
            expected=Q(0) if k<0 else Q(1)/z**k
            self.assertEqual(finite,expected)

    def test_302_bilateral_nonempty_annulus(self):
        # z=1 is inside the true ROC 1/3<|z|<2.
        z=Q(1)
        x_pos=sum((Q(1,3)**n/z**n for n in range(100)),Q(0))
        x_neg=sum((Q(1,2)**m*z**m for m in range(1,100)),Q(0))
        exact=Q(5,3)*z/((z-Q(1,3))*(2-z))
        self.assertEqual(exact,Q(5,2))
        self.assertLess(abs(float(x_pos+x_neg-exact)),1e-14)

    def test_303_bilateral_no_overlap(self):
        for z in (Q(1),Q(5,2),Q(4)):
            negative_tail_converges=abs(z)<2
            positive_tail_converges=abs(z)>3
            self.assertFalse(negative_tail_converges and positive_tail_converges)
        self.assertFalse(3<2)

    def test_304_discrete_unit_step_shifts(self):
        step=lambda n:1 if n>=0 else 0
        for n in range(-10,11):
            self.assertEqual(step(n-1),int(n>=1))
            self.assertEqual(step(n-2),int(n>=2))
            self.assertEqual(step(n+1),int(n>=-1))

    def test_302_cosine_z_complex_half_sum_not_real_part(self):
        z=2+3j
        theta=.7
        c=cos(theta)
        direct=sum(cos(n*theta)*z**(-n) for n in range(80))
        rational=z*(z-c)/(z*z-2*z*c+1)
        exp_z=z/(z-complex(c,sin(theta)))
        self.assertTrue(abs(direct-rational)<1e-12)
        self.assertTrue(abs(direct.imag)>1e-5)
        # Complex Z: ordinary real part is real-valued, cannot equal the
        # typically complex cosine transform.
        self.assertTrue(abs(direct-exp_z.real)>1e-5)


if __name__=="__main__":
    unittest.main(verbosity=2)
