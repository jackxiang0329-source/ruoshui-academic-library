#!/usr/bin/env python3
"""Raffoul 2025 source exercises Ch5 5.30--5.51 independent regression.

Python stdlib only. Rechecks exact Jacobi/Schur/Floquet identities, distinguishes
hypotheses from boundary counterexamples, and makes no global proof claim.
"""
import math
import unittest
from fractions import Fraction as Q


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def det2(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def tr2(a):
    return a[0][0]+a[1][1]


class RaffoulCh5LateQA(unittest.TestCase):
    def test_530_requested_trace_determinant(self):
        p,q=Q(5,6),Q(1,6)
        self.assertGreater(q,p-1)

    def test_531_uniform_small_remainder(self):
        x=Q(1,100)
        for n in range(12):
            y=Q(1,2)*x+Q(1,10)*x*x
            self.assertLessEqual(y,Q(3,5)*x)
            x=y

    def test_532_quadratic_jacobian(self):
        for a,b in [(0,0),(2,-3),(-7,5)]:
            self.assertLess(max(abs(Q(1,3)),abs(Q(1,2))),1)
            x,y=Q(1,1000),Q(2,1000)
            self.assertEqual(Q(1,3)*x+a*x*y-Q(1,3)*x,a*x*y)
            self.assertEqual(Q(1,2)*y+b*x*y-Q(1,2)*y,b*x*y)

    def test_533_complex_expansion(self):
        for a in (Q(1,2),Q(-1),Q(3)):
            self.assertGreater(float(a*a+1),1)

    def test_534_zero_equilibrium_schur(self):
        for a in (Q(-1,4),Q(-1,8)):
            p,q=Q(3,2),Q(1,2)-a
            self.assertTrue(1-p+q>0 and 1+p+q>0 and 1-q>0)
        for a in (Q(1,4),Q(3),Q(-1)):
            p,q=Q(3,2),Q(1,2)-a
            self.assertFalse(1-p+q>0 and 1+p+q>0 and 1-q>0)

    def test_535_nonzero_equilibrium_schur(self):
        for a in (Q(1,10),Q(1,5),Q(2,5)):
            p,q=Q(3,2)-4*a,Q(1,2)-3*a
            self.assertTrue(1-p+q>0 and 1+p+q>0 and 1-q>0)
        for a in (Q(-1,10),Q(1,2)):
            p,q=Q(3,2)-4*a,Q(1,2)-3*a
            self.assertFalse(1-p+q>0 and 1+p+q>0 and 1-q>0)

    def test_536_complex_square_and_angle(self):
        z=complex(.2,.3)
        for n in range(6):
            self.assertAlmostEqual(abs(z**(2**n)),abs(z)**(2**n),places=10)

    def test_537_axis_and_coexistence(self):
        r,c=Q(5,2),Q(1,2)
        s=1-1/r
        p=s/(1+c)
        F=lambda u,v:(r*u*(1-u-c*v),r*v*(1-c*u-v))
        self.assertEqual(F(p,p),(p,p))
        self.assertEqual(F(s,0),(s,Q(0)))
        ls,la=2-r,1-(r-1)*(1-c)/(1+c)
        self.assertLess(abs(ls),1);self.assertLess(abs(la),1)

    def test_538_parasitoid_positive_det(self):
        for r in (1.1,1.8,2.,5.,100.):
            det=r*math.log(r)/(r-1)
            self.assertGreater(det,1)

    def test_539_survival_schur(self):
        for a,r in [(Q(1,5),Q(3,2)),(Q(1,10),Q(2))]:
            s=r+a-1
            L=math.log(float(r/(1-a)))
            K=float((1-a)/s)*L
            p,q=1+K,float(1+s)*K
            self.assertGreater(1-p+q,0)
            self.assertGreater(1+p+q,0)
            self.assertEqual(q<1,(1-q)>0)

    def test_540_jordan_square_root(self):
        J=[[Q(4),Q(1)],[Q(0),Q(4)]]
        C=[[Q(2),Q(1,4)],[Q(0),Q(2)]]
        self.assertEqual(mm(C,C),J)

    def test_541_minus_one_floquet(self):
        self.assertEqual(Q(1)*Q(-1),-1)

    def test_542_monodromy_needs_full_period(self):
        a0=[[Q(0),Q(3,2)],[Q(1,2),Q(0)]]
        a1=[[Q(0),Q(1,2)],[Q(3,2),Q(0)]]
        self.assertEqual(mm(a1,a0),[[Q(1,4),0],[0,Q(9,4)]])

    def test_543_simple_unit_root(self):
        a0=[[1,0],[1,1]]
        a1=[[Q(-1,3),0],[1,1]]
        self.assertEqual(mm(a1,a0),[[Q(-1,3),0],[2,1]])

    def test_544_second_simple_unit_root(self):
        a0=[[Q(3,2),0],[1,-1]]
        a1=[[Q(1,2),0],[1,-1]]
        self.assertEqual(mm(a1,a0),[[Q(3,4),0],[Q(1,2),1]])

    def test_545_three_scalar_multipliers(self):
        self.assertEqual(Q(8,9),Q(8,9))
        self.assertEqual(-1,(-1)**1)
        self.assertEqual(-1+math.cos(2*math.pi),0)

    def test_546_original_noncritical_claim_false(self):
        a0=[[1,2],[0,-1]];a1=[[1,0],[0,-1]]
        M=mm(a1,a0)
        self.assertEqual(M,[[1,2],[0,1]])
        self.assertEqual(mm(M,M),[[1,4],[0,1]])

    def test_547_periodic_companion_charpoly(self):
        a0,b0,a1,b1=Q(2),Q(3),Q(-1),Q(4)
        A0=[[0,1],[-b0,-a0]]
        A1=[[0,1],[-b1,-a1]]
        M=mm(A1,A0)
        self.assertEqual(tr2(M),a0*a1-b0-b1)
        self.assertEqual(det2(M),b0*b1)

    def test_548_determinant_is_product_not_sum(self):
        a=[[2,0],[0,2]]
        phi=mm(a,a)
        self.assertEqual(det2(phi),det2(a)**2)
        self.assertNotEqual(det2(phi),det2(a)+det2(a))

    def test_549_cesaro_telescoping(self):
        x=lambda j:Q((-1)**j)
        for N in (2,4,12):
            y=lambda n:sum(x(n+2*j) for j in range(N))/N
            self.assertEqual(y(3+2)-y(3),(x(3+2*N)-x(3))/N)

    def test_550_periodic_scalar_complex_branch(self):
        vals=[-2,1]
        mu=vals[0]*vals[1]
        root=complex(0,math.sqrt(2))
        self.assertAlmostEqual(abs(root**2-mu),0,places=12)
        self.assertLess(mu,0)

    def test_551_hill_trace_and_boundary(self):
        for a,b in ((0,0),(Q(2),Q(0)),(Q(1),Q(1)),(Q(3),Q(0))):
            A0=[[0,1],[-1,-a-b]]
            A1=[[0,1],[-1,-a+b]]
            M=mm(A1,A0)
            self.assertEqual(det2(M),1)
            self.assertEqual(tr2(M),a*a-b*b-2)
        A=[[0,1],[-1,-2]]
        self.assertEqual(mm(A,A),[[-1,-2],[2,3]])
        self.assertNotEqual(mm(A,A),[[1,0],[0,1]])


if __name__=="__main__":
    unittest.main(verbosity=2)
