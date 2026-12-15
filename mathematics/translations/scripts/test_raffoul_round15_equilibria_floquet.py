#!/usr/bin/env python3
"""Independent algebraic regression for Raffoul §5.7–§5.8 exercises.

These finite tests supplement mathematical proofs in the TeX source;
they do not certify source-page fidelity or publication readiness.
"""
from fractions import Fraction as Q
from math import exp, log, sin, cos, pi
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CH = ROOT / "books/raffoul-difference-equations-applications-zh/chapters"
EX57 = CH / "chapter-05-part-57-exercises.tex"
EX58 = CH / "chapter-05-part-58-exercises.tex"


def hill_monodromy(a, b):
    return ((a*a-b*b-1, a-b), (-a-b, -1))


def predator_step(u, v, r, c):
    return (r*u*(1-u-c*v), r*v*(1-c*u-v))


def host_step(u, v, r, d):
    return (r*u*exp(-d*v), r*u*(1-exp(-d*v)))


def modified_host_step(u, v, a, r, d):
    return (u*(a+r*exp(-d*v)), r*u*(1-exp(-d*v)))


class RaffoulRound15EquilibriaFloquet(unittest.TestCase):
    def test_01_four_distinct_equilibria_generic(self):
        r, c = Q(2), Q(1,2)
        k = 1-Q(1)/r
        pts = [(0,0), (k,0), (0,k), (k/(1+c),k/(1+c))]
        self.assertEqual(len(set(pts)),4)
        for u,v in pts:
            self.assertEqual(predator_step(u,v,r,c),(u,v))

    def test_02_continuum_at_c_one(self):
        r,c=Q(2),Q(1)
        k=Q(1,2)
        for j in range(21):
            u=k*Q(j,20); v=k-u
            self.assertEqual(predator_step(u,v,r,c),(u,v))

    def test_03_axial_transverse_multiplier(self):
        r,c=Q(2),Q(1,2)
        self.assertEqual(r-c*(r-1),Q(3,2))
        self.assertGreater(r-c*(r-1),1)

    def test_04_interior_symmetric_multiplier(self):
        r,c=Q(5,2),Q(1,3)
        plus=2-r
        minus=1-(r-1)*(1-c)/(1+c)
        self.assertEqual((plus,minus),(Q(-1,2),Q(1,4)))
        self.assertLess(max(abs(plus),abs(minus)),1)

    def test_05_host_continuum_at_r_one(self):
        d=3
        for u in (0,0.2,0.7,2.0):
            out=host_step(u,0,1,d)
            self.assertAlmostEqual(out[0],u)
            self.assertAlmostEqual(out[1],0)

    def test_06_host_positive_equilibrium(self):
        r,d=2,3
        v=log(r)/d; u=v/(r-1)
        uu,vv=host_step(u,v,r,d)
        self.assertAlmostEqual(uu,u,places=12)
        self.assertAlmostEqual(vv,v,places=12)

    def test_07_host_unstable_determinant(self):
        for r in (1.001,1.2,2.0,3.0,20.0):
            self.assertGreater(r*log(r)/(r-1),1)

    def test_08_host_negative_second_coordinate_for_r_less_one(self):
        for r in (0.2,0.5,0.99):
            self.assertLess(log(r),0)

    def test_09_modified_host_extinction_line(self):
        a,r,d=Q(2,5),Q(3,5),2
        for u in (0,Q(1,5),Q(3,2)):
            uu,vv=modified_host_step(u,0,a,r,d)
            self.assertAlmostEqual(uu,float(u),places=12)
            self.assertAlmostEqual(vv,0.0,places=12)

    def test_10_modified_host_coexistence_fixed(self):
        a,r,d=0.6,1.1,2.0
        s=a+r-1; t=log(r/(1-a))
        u,v=t/(d*s),t/d
        uu,vv=modified_host_step(u,v,a,r,d)
        self.assertAlmostEqual(uu,u,places=12)
        self.assertAlmostEqual(vv,v,places=12)

    def test_11_modified_host_schur_all_three(self):
        a,r=0.6,1.1
        s=a+r-1; t=log(r/(1-a)); K=(1-a)*t/s
        p,q=1+K,(a+r)*K
        self.assertAlmostEqual(1-p+q,K*s,places=12)
        self.assertAlmostEqual(1+p+q,2+(2+s)*K,places=12)
        self.assertAlmostEqual(1-q,1-(a+r)*K,places=12)
        self.assertGreater(min(1-p+q,1+p+q,1-q),0)

    def test_12_modified_host_an_unstable_det_case(self):
        a,r=0.2,1.0
        s=a+r-1; K=(1-a)*log(r/(1-a))/s
        self.assertGreater((a+r)*K,1)

    def test_13_hill_monodromy_exact_trace_det(self):
        for aa in range(-5,6):
            for bb in range(-5,6):
                a,b=Q(aa,2),Q(bb,2)
                m=hill_monodromy(a,b)
                trace=m[0][0]+m[1][1]
                det=m[0][0]*m[1][1]-m[0][1]*m[1][0]
                self.assertEqual(trace,a*a-b*b-2)
                self.assertEqual(det,1)

    def test_14_hill_only_zero_parameters_give_minus_identity(self):
        for a in range(-8,9):
            for b in range(-8,9):
                m=hill_monodromy(a,b)
                is_minus_identity=(m==((-1,0),(0,-1)))
                self.assertEqual(is_minus_identity,(a,b)==(0,0))

    def test_15_hill_plus_identity_impossible(self):
        for a in range(-5,6):
            for b in range(-5,6):
                self.assertNotEqual(hill_monodromy(a,b),((1,0),(0,1)))

    def test_16_hill_boundary_plus_two_is_nontrivial(self):
        for a,b in ((2,0),(-2,0),(3,5**.5),(5,21**.5)):
            m=hill_monodromy(a,b)
            self.assertAlmostEqual(m[0][0]+m[1][1],2)
            self.assertNotEqual(m,((1,0),(0,1)))

    def test_17_periodic_affine_cesaro_identity(self):
        M,b=Q(1,2),Q(1,3)
        y=[Q(0)]
        for _ in range(24):
            y.append(M*y[-1]+b)
        for n in range(1,24):
            avg=sum(y[:n],Q(0))/n
            self.assertEqual((1-M)*avg,b+(y[0]-y[n])/n)

    def test_18_periodic_no_fixed_point_unbounded_scalar(self):
        M,b=Q(1),Q(1,3)
        y=Q(0)
        for n in range(200):
            self.assertEqual(y,Q(n,3))
            y=M*y+b
        self.assertGreater(y,60)

    def test_19_TeX_57_source_contains_new_boundaries(self):
        s=EX57.read_text(encoding="utf-8")
        for fragment in ("c_1=1", "r=1", "J_*=", "1-p+q=Ks"):
            self.assertIn(fragment,s)

    def test_20_TeX_58_contains_Hill_and_Cesaro_proofs(self):
        s=EX58.read_text(encoding="utf-8")
        self.assertIn("Cesaro",s)
        self.assertIn("M=A_1A_0",s)
        self.assertIn("0<\\alpha^2-\\beta^2<4",s)


    def test_21_Jordan_square_root_exact(self):
        # J = [[4,1],[0,4]], R = [[2,1/4],[0,2]].
        z=Q(2); t=Q(1,4)
        self.assertEqual(z*z,Q(4))
        self.assertEqual(2*z*t,Q(1))

    def test_22_Jordan_cubic_root_exact(self):
        # J = [[8,1],[0,8]], R = [[2,1/12],[0,2]].
        z=Q(2); t=Q(1,12)
        self.assertEqual(z**3,8)
        self.assertEqual(3*z*z*t,1)

    def test_23_real_rotation_squares_to_J(self):
        # J = [[0,1],[-1,0]] corresponds to z=-i.
        theta=-pi/4
        aa,bb=cos(theta),-sin(theta)
        # C = [[aa,bb],[-bb,aa]]; C^2 = [[aa²-bb²,2aa bb],[-2aa bb,aa²-bb²]]
        self.assertAlmostEqual(aa*aa-bb*bb,0,places=12)
        self.assertAlmostEqual(2*aa*bb,1,places=12)

    def test_24_periodic_scalar_one_step_formula(self):
        a,g=Q(2),Q(3)
        M=a
        H=1/(1/M-1)
        S=g/a
        x=H*S
        self.assertEqual(x,-3)
        self.assertEqual(a*x+g,x)

    def test_25_periodic_scalar_two_step_formula(self):
        a0,a1=Q(2),Q(1,3)
        g0,g1=Q(1),Q(2)
        Phi0,Phi1,Phi2,Phi3=Q(1),a0,a1*a0,a0*a1*a0
        M=Phi2
        H=1/(1/M-1)
        S0=g0/Phi1+g1/Phi2
        S1=g1/Phi2+g0/Phi3
        x0=Phi0*H*S0
        x1=Phi1*H*S1
        self.assertEqual((x0,x1),(7,15))
        self.assertEqual(a0*x0+g0,x1)
        self.assertEqual(a1*x1+g1,x0)

    def test_26_critical_forcing_can_still_have_periodic_solution(self):
        M,b=Q(1),Q(0)
        for x in (Q(-3),Q(0),Q(7,2)):
            self.assertEqual(M*x+b,x)

    def test_27_TeX_Jordan_roots_and_periodic_forcing_present(self):
        s=EX58.read_text(encoding="utf-8")
        self.assertIn(r"\zeta^T=\lambda",s)
        self.assertIn(r"S(n+T)=M^{-1}S(n)",s)
        self.assertIn("不需",EX57.read_text(encoding="utf-8") + s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
