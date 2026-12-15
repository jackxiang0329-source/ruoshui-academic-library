#!/usr/bin/env python3
"""Source-linked exact/quantitative QA for Raffoul (2025), Chapter 5 5.1--5.29.

The original PDF is physical pp292--296,304--305,312--313,323,331--333,344--345.
Tests run on Python standard library only. Passing tests is not a whole-book proof.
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


def amatrix(n):
    a=Q(n+1,n+2)
    return [[Q(0),a],[Q(-1),Q(-1)]]


class RaffoulCh5StrictMath(unittest.TestCase):
    def test_501_power_iteration(self):
        x=Q(7,10)
        for k in range(1,6):
            x=x*x
            self.assertEqual(x,Q(7,10)**(2**k))
        self.assertLess(x,Q(1,10000))

    def test_502_logistic_scale_and_r3_critical(self):
        r,d,x=Q(3),Q(7),Q(2,5)
        y=r*x/d
        self.assertEqual(y*(r-d*y),r*(r*x*(1-x))/d)
        p=Q(2,3)
        f=lambda z:3*z*(1-z)
        for h in [Q(-1,10),Q(1,8),Q(1,20)]:
            self.assertEqual(f(f(p+h))-p,h-18*h**3-27*h**4)

    def test_503_positive_fractional_equilibrium(self):
        d,b=Q(7),Q(3)
        f=lambda x:d*x/(b+x)
        p=d-b
        self.assertEqual(f(p),p)
        self.assertLess(b/d,1)
        self.assertGreater(d/b,1)

    def test_504_right_cobweb_converges_below_half(self):
        x=Q(4,5)
        f=lambda z:2*z*(1-z)
        x=f(x)
        self.assertLess(x,Q(1,2))
        for _ in range(12):
            y=f(x)
            self.assertLess(x,y)
            self.assertLess(y,Q(1,2))
            x=y

    def test_505_positive_equilibria_unstable(self):
        phi=(1+math.sqrt(5))/2
        self.assertAlmostEqual(phi**3-phi**2,phi)
        self.assertGreater(3*phi**2-2*phi,1)
        self.assertAlmostEqual(math.sqrt(math.e)*math.log(math.e),math.sqrt(math.e))

    def test_506_odd_cubic_three_equilibria(self):
        mu=Q(3,5)
        p2=1-mu
        self.assertTrue(0<mu<1)
        self.assertGreater(mu+3*p2,1)

    def test_507_ricker_flip_cubic(self):
        p=2.
        F=lambda x:math.exp(2)*x*math.exp(-x)
        for h in (1e-3,-1e-3,2e-3):
            z=F(F(p+h))-p
            self.assertAlmostEqual((z-h)/h**3,-1/3,delta=0.01)

    def test_508_fold_alpha_four(self):
        f=lambda x:4*x*x*(1-x)
        for x in (Q(2,5),Q(3,5)):
            self.assertEqual(f(x)-x,-x*(2*x-1)**2)

    def test_508_flip_alpha_16_over_3(self):
        p=Q(3,4)
        f=lambda x:Q(16,3)*x*x*(1-x)
        h=Q(1,100000)
        self.assertLess(abs(float((f(f(p+h))-p-h)/h**3+Q(704,9))),0.02)

    def test_509_fold_and_two_positive_fixed_points(self):
        d,a=Q(4),Q(5)
        f=lambda x:a*x*x/(d+x*x)
        self.assertEqual((f(Q(1)),f(Q(4))),(Q(1),Q(4)))
        self.assertGreater(2*d/(d+Q(1)),1)
        self.assertLess(2*d/(d+Q(16)),1)
        fold=lambda x:4*x*x/(4+x*x)
        for x in (Q(3,2),Q(5,2)):
            self.assertEqual(fold(x)-x,-x*(x-2)**2/(4+x*x))

    def test_510_alpha_parameter_and_fold(self):
        d,h,a=Q(1),Q(1),Q(5)
        p=(3+math.sqrt(5))/2
        q=(3-math.sqrt(5))/2
        F=lambda x:float(a)*x/(float(d)+x)-float(h)
        self.assertAlmostEqual(F(p),p)
        self.assertAlmostEqual(F(q),q)
        self.assertLess(5/(1+p)**2,1)
        self.assertGreater(5/(1+q)**2,1)

    def test_511_alpha_two_flip(self):
        p=1/math.sqrt(2)
        f=lambda x:2*x*(1-x*x)
        h=1e-3
        self.assertAlmostEqual((f(f(p+h))-p-h)/h**3,-32,delta=0.1)

    def test_512_uniform_vs_nonuniform_decay(self):
        for n0 in (2,20,200):
            for k in (0,1,10):
                ratio=Q(n0-1,n0+k-1)
                self.assertLessEqual(ratio,1)
                self.assertLessEqual(ratio*Q(1,2)**k,Q(1,2)**k)
        self.assertGreater(Q(100000-1,100000+50-1),Q(99,100))

    def test_513_uniform_geometric_product(self):
        a=Q(3,4)
        x=Q(7)
        for k in range(15):
            self.assertLessEqual(abs(x),Q(7)*a**k)
            x=a*x

    def test_515_example_514_periodic_fundamental(self):
        I=[[Q(1),Q(0)],[Q(0),Q(1)]]
        S=[[Q(0),Q(1)],[Q(1),Q(0)]]
        for m in range(12):
            even=[[Q(3,4)**m*I[i][j] for j in range(2)] for i in range(2)]
            odd=[[Q(3,2)*Q(3,4)**m*S[i][j] for j in range(2)] for i in range(2)]
            self.assertEqual(mm([[0,Q(3,2)],[Q(3,2),0]],even),odd)
            after=[[Q(3,4)**(m+1)*I[i][j] for j in range(2)] for i in range(2)]
            self.assertEqual(mm([[0,Q(1,2)],[Q(1,2),0]],odd),after)

    def test_516_corrected_fundamental_matrix(self):
        ae=[[Q(0),Q(3,2)],[Q(1,2),Q(0)]]
        ao=[[Q(0),Q(1,2)],[Q(3,2),Q(0)]]
        self.assertEqual(mm(ao,ae),[[Q(1,4),Q(0)],[Q(0),Q(9,4)]])
        self.assertEqual(det2([[Q(2),Q(0)],[Q(0),Q(0)]]),0)
        for m in range(10):
            E=[[Q(1,4)**m,Q(0)],[Q(0),Q(9,4)**m]]
            O=mm(ae,E)
            self.assertEqual(mm(ao,O),[[Q(1,4)**(m+1),0],[0,Q(9,4)**(m+1)]])
            self.assertNotEqual(det2(E),0)
            self.assertNotEqual(det2(O),0)

    def test_517a_contractivity(self):
        for n in range(25):
            col2=(abs(math.cos(n*math.pi))+abs(math.sin(n)))/3
            self.assertLessEqual(max(.5,col2),2/3+1e-12)

    def test_517b_exact_three_step_contraction(self):
        I=[[Q(1),Q(0)],[Q(0),Q(1)]]
        for n in range(150):
            B=mm(amatrix(n+2),mm(amatrix(n+1),amatrix(n)))
            Bt=[[B[j][i] for j in range(2)] for i in range(2)]
            D=mm(Bt,B)
            D=[[I[i][j]-D[i][j] for j in range(2)] for i in range(2)]
            self.assertGreater(D[0][0],0)
            self.assertGreater(det2(D),0)
        ainf=[[0,1],[-1,-1]]
        self.assertEqual(mm(ainf,mm(ainf,ainf)),I)

    def test_518_putzer_combinatorial_bound(self):
        r=Q(1,2)
        for n in range(2,30):
            conv=sum(r**(n-1-j)*j*r**(j-1) for j in range(1,n))
            self.assertEqual(conv,Q(n*(n-1),2)*r**(n-2))

    def test_519_spectral_characteristics(self):
        mats=[
            ([[Q(0),Q(-1)],[Q(1),Q(0)]],Q(0),Q(1)),
            ([[Q(0),Q(1)],[Q(-1),Q(-2)]],Q(-2),Q(1)),
            ([[Q(1,4),Q(1)],[Q(1,4),Q(1,4)]],Q(1,2),Q(-3,16))]
        for A,t,d in mats:
            self.assertEqual(tr2(A),t)
            self.assertEqual(det2(A),d)

    def test_520_summable_perturbation_bound(self):
        for n0 in (0,1,7,70):
            prod=1.
            rho=1/math.sqrt(2)
            for n in range(n0,n0+30):
                prod*=rho+2/(n*n+1)
                self.assertLessEqual(prod, math.exp(2*math.sqrt(2)*2)*rho**(n-n0+1)+1e-10)

    def test_521_522_constant_matrix_polynomials(self):
        self.assertEqual(Q(1)*Q(-1)-Q(-5)*Q(1,4),Q(1,4))
        # A_522 has eigenvalues -1/2 and +-1/sqrt(6).
        A=[[Q(0),Q(0),Q(1,2)],
           [Q(-1),Q(-1,2),Q(5,4)],
           [Q(1,3),Q(0),Q(0)]]
        # Verify the Cayley-Hamilton polynomial (t+1/2)(t^2-1/6).
        A2=mm(A,A);A3=mm(A2,A)
        for i in range(3):
            for j in range(3):
                target=A3[i][j]+Q(1,2)*A2[i][j]-Q(1,6)*A[i][j]-Q(1,12)*int(i==j)
                self.assertEqual(target,0)

    def test_525_product_ues(self):
        alpha,beta=Q(3,4),Q(1,2)
        for n0 in (0,2,10):
            x=Q(1)
            for k in range(15):
                self.assertLessEqual(float(x), math.exp(1/(float(alpha)*(1-float(beta))))*float(alpha)**k)
                x*=alpha+beta**(n0+k)

    def test_526_exact_source_spectra(self):
        mats=[
            ([[6,3],[4,7]],13,30),
            ([[0,2],[3,0]],0,-6),
            ([[-Q(1,6),-1],[Q(1,3),1]],Q(5,6),Q(1,6)),
            ([[2,5],[-1,-2]],0,1),
            ([[-3,-2],[13,7]],4,5),
            ([[-1,-1],[2,1]],0,1),
            ([[3,-7],[1,-2]],1,1)
        ]
        for A,t,d in mats:
            self.assertEqual(tr2(A),t)
            self.assertEqual(det2(A),d)
        for i in (3,5):
            A=mats[i][0]
            self.assertEqual(mm(A,A),[[-1,0],[0,-1]])
        A=mats[6][0]
        self.assertEqual(mm(A,mm(A,A)),[[-1,0],[0,-1]])

    def test_527_non_diagonalizable_real_jordan(self):
        A=[[1,1],[0,1]]
        self.assertEqual(tr2(A),2)
        self.assertEqual(det2(A),1)
        self.assertNotEqual(A,[[1,0],[0,1]])


if __name__ == "__main__":
    unittest.main(verbosity=2)
