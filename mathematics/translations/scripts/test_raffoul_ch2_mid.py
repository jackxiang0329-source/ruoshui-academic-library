#!/usr/bin/env python3
"""Independent source-linked Raffoul Chapter 2 exercises 2.21--2.46 regressions.

Source: user's original 2025 PDF physical pp 102--103, 113--116, 123--124,
131, 134--135. These checks are necessary, not a full proof or print QA.
"""
import math
import unittest
from fractions import Fraction as Q


def recurrence(x, co, n):
    return sum(co[j] * x(n + j) for j in range(len(co)))


class RaffoulChapter2MiddleQA(unittest.TestCase):
    def test_221_polynomial_times_nonzero_exponential(self):
        # Nonzero Vandermonde minor at n=0,1,2 for 1,n,n^2.
        m = [[1, 0, 0], [1, 1, 1], [1, 2, 4]]
        det = m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
        self.assertEqual(det, 2)

    def test_222_independence(self):
        self.assertEqual(8*5-14*2, 12)
        self.assertNotEqual(1*3-2*2, 0)

    def test_223_fundamental_sets(self):
        for n in range(10):
            y1, y2, y3 = 3**n+1, 1-(-1)**n, 3**n+(-1)**n
            self.assertEqual(y1-y2, y3)
            self.assertEqual(3**n*((n+1)*3**(n+1)) - 3**(n+1)*(n*3**n), 3**(2*n+1))
            self.assertEqual(5**n*(-5)**(n+1)-5**(n+1)*(-5)**n, -10*(-25)**n)
        self.assertEqual((-1-1)*(2-1)*(2+1), -6)

    def test_224_double_root_ivp(self):
        x=lambda n:(1-Q(5,2)*n)*2**n
        self.assertEqual((x(0),x(1)),(1,-3))
        for n in range(12):self.assertEqual(recurrence(x,[4,-4,1],n),0)

    def test_225_affine_shift(self):
        alpha,beta,d=Q(-2),Q(4),Q(3)
        gamma=(1+alpha+beta)*d
        y=lambda n:Q(n*n+2)
        x=lambda n:y(n)+d
        for n in range(6):
            self.assertEqual(recurrence(x,[beta,alpha,1],n)-gamma,
                             recurrence(y,[beta,alpha,1],n))

    def test_226_characteristic_factorization(self):
        for r in range(-6,7):
            self.assertEqual((r*r+4)*(r*r-9)**2*(r+2)**2,
                (r*r+4)*(r-3)**2*(r+3)**2*(r+2)**2)

    def test_227_characteristic_factorization(self):
        for r in range(-6,7):
            self.assertEqual((r*r+4)**2*(r*r+3*r+2)**3*(r+5)**2,
                (r*r+4)**2*(r+1)**3*(r+2)**3*(r+5)**2)

    def test_228_ivp(self):
        x=lambda n:2-(-2)**n
        self.assertEqual((x(0),x(1)),(1,4))
        for n in range(10):self.assertEqual(recurrence(x,[-2,1,1],n),0)

    def test_229_230_231_factors(self):
        for r in range(-6,7):
            self.assertEqual(r**3-r*r-4*r+4,(r-1)*(r-2)*(r+2))
            self.assertEqual(r**4-2*r**3+3*r*r+2*r-4,(r-1)*(r+1)*(r*r-2*r+4))
            self.assertEqual(r**4+2*r**3+3*r*r+2*r+1,(r*r+r+1)**2)

    def test_232_ivp(self):
        x=lambda n:3*n*Q(1,3)**n
        self.assertEqual((x(0),x(1)),(0,1))
        for n in range(10):self.assertEqual(recurrence(x,[1,-6,9],n),0)

    def test_233_zero_double_root(self):
        for a,b in [(Q(1),Q(2)),(Q(-5),Q(7))]:
            x=lambda n:a if n==0 else (b if n==1 else Q(0))
            for n in range(10):self.assertEqual(x(n+2),0)
            # n*0**n is zero at every nonnegative integer under 0**0=1.
            self.assertTrue(all(n*0**n==0 for n in range(10)))

    def test_234_fibonacci_and_limit(self):
        x=[1,2]
        for i in range(55):x.append(x[-1]+x[-2])
        self.assertEqual(x[10],144)
        self.assertTrue(math.isclose(x[-1]/x[-2], (1+math.sqrt(5))/2,rel_tol=1e-12))

    def test_235_236_resonance_discrimination(self):
        # sin(2n) corresponds to e^(2i*n), not to the root 2i.
        self.assertGreater(abs(complex(math.cos(2),math.sin(2))-2j),1)
        root=complex(1,math.sqrt(3))
        self.assertTrue(abs(root*root-2*root+4)<1e-12)
        self.assertEqual((1-1)*(1+4)*(1-2+4)*(1+5)**2,0)

    def test_237_a(self):
        x=lambda n:-Q(1,2)-Q(3,10)*(-3)**n+Q(4,5)*2**n
        self.assertEqual((x(0),x(1)),(0,2))
        for n in range(10):self.assertEqual(recurrence(x,[-3,2,1],n),4*2**n)

    def test_237_b(self):
        x=lambda n:Q(n,4)+Q(n,3)*(-3)**n
        for n in range(10):self.assertEqual(recurrence(x,[-3,2,1],n),1+4*(-3)**n)

    def test_237_c(self):
        den=17+8*math.cos(2)
        xp=lambda n:((4+math.cos(2))*math.sin(n)-math.sin(2)*math.cos(n))/den
        for n in range(10):self.assertTrue(math.isclose(xp(n+2)+4*xp(n),math.sin(n),rel_tol=1e-11,abs_tol=1e-11))

    def test_237_d(self):
        x=lambda n:(-4*Q(-1,2)**n+2*n*Q(-1,2)**n+3*n*n-8*n+4)/27
        self.assertEqual((x(0),x(1)),(0,0))
        for n in range(10):self.assertEqual(recurrence(x,[1,4,4],n),n*n)

    def test_237_e(self):
        x=lambda n:4**n*(-4*math.cos(n*math.pi/3)/3+math.sin(n*math.pi/3)/(2*math.sqrt(3)))+2**n/3+2
        self.assertTrue(all(math.isclose(x(n),1,abs_tol=1e-10) for n in (0,1)))
        for n in range(7):self.assertTrue(math.isclose(recurrence(x,[16,-4,1],n),4*2**n+26,rel_tol=1e-10,abs_tol=1e-9))

    def test_237_f_g(self):
        xf=lambda n:2*2**n+4*5**n-6*4**n
        xg=lambda n:Q(4,3)*(2**n-5**n)+Q(4,5)*n*5**n
        for x,forcing in [(xf,lambda n:12*4**n),(xg,lambda n:12*5**n)]:
            self.assertEqual((x(0),x(1)),(0,0))
            for n in range(10):self.assertEqual(recurrence(x,[10,-7,1],n),forcing(n))

    def test_237_h(self):
        theta=math.atan(.5)
        x=lambda n:math.sqrt(5)**n*(math.sin(n*theta)-3*math.cos(n*theta))+2*n+1
        for n,v in [(0,-2),(1,-2),(2,0)]:self.assertTrue(math.isclose(x(n),v,abs_tol=1e-10))
        for n in range(7):self.assertTrue(math.isclose(recurrence(x,[-5,9,-5,1],n),4,abs_tol=1e-8))

    def test_238_variation_of_constants(self):
        solutions=[(lambda n:Q(5**n,8),[3,-4,1],lambda n:5**n),
            (lambda n:Q(n*(n-1)*(n-2),6),[1,-2,1],lambda n:n),
            (lambda n:Q(n*2**n,8),[-4,0,1],lambda n:2**n),
            (lambda n:Q(3**n,8),[2,-1,-2,1],lambda n:3**n)]
        for x,c,forcing in solutions:
            for n in range(10):self.assertEqual(recurrence(x,c,n),forcing(n))

    def test_239_ivp(self):
        x=lambda n:Q(1,4)+Q(2,3)*2**n+Q(5**n,12)
        self.assertEqual((x(0),x(1)),(1,2))
        for n in range(10):self.assertEqual(recurrence(x,[2,-3,1],n),5**n)

    def test_240_241_polynomials(self):
        x=lambda n:Q(n*n,2)+3*n+Q(23,4)
        y=lambda n:Q(8*n-5*n*n,25)
        for n in range(10):
            self.assertEqual(recurrence(x,[6,-5,1],n),n*n+3*n+2)
            self.assertEqual(recurrence(y,[6,-7,1],n),-1+2*n)

    def test_242_243_244_recover_equations(self):
        for n in range(1,12):
            x=lambda k:Q(5)*2**k + k*3**(k-1)
            self.assertEqual(x(n+1)-2*x(n),(n+3)*3**(n-1))
            z=lambda k:Q(2)*k*k-Q(5)*k
            self.assertEqual(n*(n+1)*z(n+2)-2*n*(n+2)*z(n+1)+(n+1)*(n+2)*z(n),0)
            u=lambda k:Q(3,k)+Q(2)
            self.assertEqual((n+2)*u(n+2)-2*(n+1)*u(n+1)+n*u(n),0)

    def test_245_246_trig_and_affine(self):
        theta=.7
        for n in range(10):
            for f in (lambda k:math.cos(k*theta),lambda k:math.sin(k*theta)):
                self.assertTrue(math.isclose(f(n+2)-2*math.cos(theta)*f(n+1)+f(n),0,abs_tol=1e-12))
            x=lambda k:Q(4)*2**k-Q(5)*3**k+Q(1,2)
            self.assertEqual(recurrence(x,[6,-5,1],n),1)
        # Resonant real case theta=pi: sin(n*pi)=0, repeated root -1.
        x=lambda n:(2+3*n)*(-1)**n
        for n in range(10):self.assertEqual(recurrence(x,[1,2,1],n),0)


    def test_247_reciprocal_riccati_linearization(self):
        b,c,x0=Q(2),Q(3),Q(1)
        x1=-b*x0/(x0+c)
        y0,y1=1/x0,1/x1
        self.assertEqual(x0*x1+c*x1+b*x0,0)
        self.assertEqual(b*y1+c*y0+1,0)

    def test_248_variable_coefficient_quotient_transform(self):
        y=lambda n:Q(2**n+n+1)
        c=lambda n:Q(n+2)
        b=lambda n:Q(3+n)
        x=lambda n:y(n+1)/y(n)-c(n)
        for n in range(10):
            a=(x(n)+c(n))*x(n+1)+b(n)*x(n)
            self.assertEqual(y(n+2)+(b(n)-c(n+1))*y(n+1)-(a+b(n)*c(n))*y(n),0)

    def test_251_auxiliary_spectral_stability(self):
        import cmath
        for a,expected in [(Q(-1),False),(Q(0),True),(Q(1,8),True),
                           (Q(1,4),True),(Q(3,4),True),(Q(1),True),(Q(2),False)]:
            disc=cmath.sqrt(1-4*float(a))
            roots=((1+disc)/2,(1-disc)/2)
            self.assertEqual(max(abs(r) for r in roots)<=1+1e-12,expected)
        for a in (Q(1,8),Q(1,4),Q(3,4)):
            disc=cmath.sqrt(1-4*float(a))
            roots=((1+disc)/2,(1-disc)/2)
            self.assertLess(max(abs(r) for r in roots),1)



    def test_201_affine_shifted_start_and_zero_a(self):
        starts = (-3, 0, 5)
        for n0 in starts:
            for a,b,x0 in ((Q(0),Q(2),Q(-3)),(Q(1),Q(4),Q(7)),(Q(3,2),Q(-5),Q(2))):
                def closed(n):
                    m=n-n0
                    if a==1:
                        return x0+m*b
                    return a**m*x0+b*(a**m-1)/(a-1)
                self.assertEqual(closed(n0),x0)
                for n in range(n0,n0+12):
                    self.assertEqual(closed(n+1),a*closed(n)+b)

    def test_202_three_initial_value_problems(self):
        xa=lambda n:11*2**n-5
        xb=lambda n:5*n+16
        xc=lambda n:Q(34,3)*4**(n-2)-Q(7,3)
        self.assertEqual(xa(0),6)
        self.assertEqual(xb(-2),6)
        self.assertEqual(xc(2),9)
        for n in range(11):
            self.assertEqual(xa(n+1),2*xa(n)+5)
            self.assertEqual(xb(n-1),xb(n-2)+5)
            self.assertEqual(xc(n+3),4*xc(n+2)+7)

    def test_203_superposition_with_variable_coefficient(self):
        a=lambda n:Q(n+2,n+3)
        x1=lambda n:Q(n*n+1)
        x2=lambda n:Q(3*n-7)
        z=lambda n:x1(n)+x2(n)
        for n in range(12):
            b1=x1(n+1)-a(n)*x1(n)
            b2=x2(n+1)-a(n)*x2(n)
            self.assertEqual(z(n+1),a(n)*z(n)+b1+b2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
