#!/usr/bin/env python3
"""Raffoul (2025) original PDF, physical pp409--470, Chapter 6 Q2 tests.
Tests are math spot checks, not a replacement for proofs or PDF compilation.
"""
import math
import unittest
from fractions import Fraction as Q


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [list(z) for z in zip(*A)]


class RaffoulCh6QA(unittest.TestCase):
    def test_601_nonzero_equilibrium(self):
        x, y = 2**.5, -2**.5
        self.assertAlmostEqual(y*(1-y*y), x)
        self.assertAlmostEqual(x*(1-y*y), y)

    def test_602_scalar_global_bound(self):
        a,b=Q(1,3),Q(1,4)
        for x in (0,.1,-2.5,10):
            f=float(a)*x*math.sin(x)+float(b)*x/(1+abs(x))
            self.assertLessEqual(abs(f),float(abs(a)+abs(b))*abs(x)+1e-12)

    def test_603_f_zero_counterexample(self):
        x,y=Q(1,10),Q(2,10)
        for _ in range(4):x,y=y,-x
        self.assertEqual((x,y),(Q(1,10),Q(2,10)))

    def test_604_lyapunov_increment(self):
        for x,y in [(Q(1,4),Q(1,3)),(Q(0),Q(1,2)),(Q(-1,7),Q(2,5))]:
            X,Y=y-x**3,-x-x*x*y
            self.assertEqual(X*X+Y*Y-(x*x+y*y),(x*x+y*y)*x**4)

    def test_605_complete_radial_basin(self):
        for r in (Q(1,10),Q(1),Q(3,2)):
            h=r*(1-r)**2
            self.assertLess(h,r)
        self.assertEqual(Q(2)*(1-Q(2))**2,Q(2))
        self.assertGreater(Q(3)*(1-Q(3))**2,Q(3))

    def test_606_exact_axis_two_cycle(self):
        F=lambda x,y:(y*(Q(1,2)+x*x),2*x*(1-y*y))
        for u in (Q(1,100),Q(-1,3),Q(1,5)):
            self.assertEqual(F(*F(u,0)),(u,0))

    def test_606_energy_exact(self):
        F=lambda x,y:(y*(Q(1,2)+x*x),2*x*(1-y*y))
        for x,y in [(Q(1,3),Q(1,7)),(Q(0),Q(1,2)),(Q(-1,4),Q(1,5))]:
            X,Y=F(x,y)
            self.assertEqual(4*X*X+Y*Y-4*x*x-y*y,4*x*x*y*y*(x*x+y*y-1))

    def test_607_609_eigenvalue_moduli(self):
        self.assertGreater(2**.5,1)
        self.assertGreater(abs((-1+13**.5)/2),1)
        self.assertGreater(abs((-1-13**.5)/2),1)

    def test_608_basin_only_origin(self):
        # x1 never changes; with x1=0, x2 never changes either.
        for x,y in ((Q(1,10),Q(1,5)),(Q(0),Q(1,3))):
            X,Y=x,y
            for _ in range(10):X,Y=X,Y-X*X*Y**3
            self.assertNotEqual((X,Y),(0,0))

    def test_610_nonradial_functions(self):
        for t in (Q(10),Q(100)):
            self.assertEqual((t-t)**2,0)
            self.assertLess((2*t*t)/(1+2*t*t),1)

    def test_611_radial_expansion(self):
        r=Q(1,100)
        self.assertGreater(2*r*(r-1)**2,r)

    def test_612_strict_product_quadratic(self):
        for x,y in [(1,2),(-1,1),(1,-3),(-2,-3)]:
            self.assertGreater((x+y)**2,x*y)

    def test_613_other_equilibrium_derivative(self):
        a=Q(2,3);p2=1/(2*a)
        self.assertEqual(Q(1,2)+3*a*p2,2)

    def test_614_exact_three_step_identity(self):
        A=[[0,1],[-1,-1]]
        self.assertEqual(matmul(A,matmul(A,A)),[[1,0],[0,1]])

    def test_616_radial_factor(self):
        t=Q(1,2);r=Q(1,10)
        self.assertGreater(r*(1+(t-r)**2),r)

    def test_617_exact_critical_radius(self):
        c=3**.5/2
        for t in (.2,c,1.3):
            H=lambda rad:rad*((t-rad)**2+.25)
            self.assertAlmostEqual(H(t+c),t+c)
            if t<=c:self.assertLess(H((t+c)/2),(t+c)/2)
            else:self.assertGreater(H(.001),.001)

    def test_618_two_step_norm(self):
        A=[[Q(1,2),Q(1,2)],[-Q(1,2),Q(1,3)]]
        A2=matmul(A,A)
        self.assertEqual(A2,[[0,Q(5,12)],[-Q(5,12),-Q(5,36)]])
        self.assertEqual(max(sum(abs(A2[i][j]) for i in range(2)) for j in range(2)),Q(5,9))

    def test_619_axis_periods_and_energy(self):
        for a in (-1,1):
            F=lambda x,y:(y,Q(a)*x/(1+y*y))
            for u in (Q(1,9),Q(-1,4)):
                v=(u,Q(0))
                for _ in range(4):v=F(*v)
                self.assertEqual(v,(u,0))

    def test_621_weighted_energy(self):
        e=Q(3,4); enext=Q(1,2);x,y=Q(1,4),Q(1,3)
        self.assertEqual(enext*y*y+(e*x)**2-(e*x*x+y*y),
                         (e*e-e)*x*x+(enext-1)*y*y)

    def test_622_column_norm(self):
        for e in (Q(0),Q(1,5),Q(1,2)):
            self.assertEqual(max(1,e+Q(1,2)),1)

    def test_623_uniform_local_contraction(self):
        E=Q(100);rho=Q(1,20);q=E*rho*rho
        self.assertLess(q,1)
        for x in (rho,-rho,Q(1,100)):
            self.assertLessEqual(abs(E*x**3),q*abs(x))

    def test_624_telescoping_and_nondecay(self):
        for N in (1,2,5,20,100):
            prod=Q(1)
            for n in range(N):prod*=1-Q(1,(n+2)**2)
            self.assertEqual(prod,Q(N+2,2*(N+1)))
            self.assertGreater(prod,Q(1,2))

    def test_625_volterra_counterexample(self):
        x=Q(1)
        for n in range(8):x*=1-Q(1,(n+2)**2)
        self.assertEqual(x,Q(10,18))

    def test_626_627_uniformity(self):
        for n in (0,3,100):
            self.assertGreaterEqual(1+n*n,1)
            self.assertLessEqual(Q(1,1+n*n),1)

    def test_628_629_energy_cancellation(self):
        a,b,x,y=Q(1,3),Q(1,4),Q(2),Q(-3)
        for X,Y in ((-a*x+b*y,a*x+b*y),(a*x-b*y,a*x+b*y)):
            self.assertEqual(X*X+Y*Y,2*a*a*x*x+2*b*b*y*y)

    def test_630_631_exact_lyapunov_matrices(self):
        I=[[Q(1),Q(0)],[Q(0),Q(1)]]
        entries=[([[Q(1),Q(-5)],[Q(1,4),Q(-1)]],
                  [[Q(11,5),-Q(28,5)],[-Q(28,5),Q(144,5)]]),
                 ([[Q(1,2),Q(1,2)],[Q(1,2),Q(1,3)]],
                  [[Q(92,21),Q(60,21)],[Q(60,21),Q(72,21)]])]
        for A,B in entries:
            left=matmul(transpose(A),matmul(B,A))
            self.assertEqual([[left[i][j]-B[i][j] for j in range(2)] for i in range(2)],
                             [[-I[i][j] for j in range(2)] for i in range(2)])

    def test_632_positive_quadratic(self):
        x,y=Q(2),Q(-3)
        self.assertEqual((2*x+y)**2+(-2*y)**2-x*x-y*y,3*x*x+4*x*y+4*y*y)

    def test_633_quadratic_energy(self):
        x,y=Q(1,4),Q(-1,5);X=-x/2-x*y;Y=-y/2+x*x
        self.assertEqual(X*X+Y*Y-x*x-y*y,(x*x-Q(3,4))*(x*x+y*y))

    def test_634_scalar_local_contraction(self):
        for x in (Q(1,5),Q(-1,5)):
            self.assertLessEqual(abs(Q(1,4)*x+x*x),Q(1,2)*abs(x))

    def test_635_no_linear_gain(self):
        R,l,n0=Q(1,2),Q(1),0
        ratios=[float(abs(R)*(Q(2)**(-l*n0))*x**Q(-2,3))
                for x in (Q(1,8),Q(1,64),Q(1,512))]
        self.assertTrue(ratios[0]<ratios[1]<ratios[2])

    def test_637_geometric_kernel_sum(self):
        for n in (0,1,5):
            finite=sum(Q(1,2**(s+n+3)) for s in range(n+1,n+30))
            expected=Q(1,2**(2*n+3))
            self.assertLess(expected-finite,Q(1,10**6))


if __name__=="__main__":
    unittest.main(verbosity=2)
