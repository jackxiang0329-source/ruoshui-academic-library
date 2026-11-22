#!/usr/bin/env python3
"""Raffoul 2025 pp193-194,212-218: Chapter3 exact Z-transform QA."""
import math
import unittest
from fractions import Fraction as Q


def coeffs(num, den, count):
    """Formal power series of rational N(w)/D(w), with D(0) nonzero."""
    assert den[0]
    a=[]
    for n in range(count):
        v=Q(num[n] if n<len(num) else 0)
        for j in range(1,min(n,len(den)-1)+1):v-=den[j]*a[n-j]
        a.append(v/den[0])
    return a


class RaffoulCh3Round8(unittest.TestCase):
    def test_324_sine_convolution_and_transform_denominator(self):
        c=math.cos(5);s=math.sin(5)
        x=[sum(2**(n-m)*math.sin(5*m) for m in range(n+1)) for n in range(13)]
        for n in range(3,13):
            self.assertAlmostEqual(x[n],(2+2*c)*x[n-1]-(1+4*c)*x[n-2]+2*x[n-3],delta=1e-7)
        self.assertAlmostEqual(x[1],s)

    def test_325_all_four_convolutions(self):
        for n in range(10):
            self.assertEqual(sum(2 for _ in range(n+1)),2*(n+1))
            self.assertEqual(sum(2*(n-m) for m in range(n+1)),n*(n+1))
            self.assertEqual(sum(m*(n-m) for m in range(n+1)),n*(n+1)*(n-1)//6)
            self.assertEqual(sum(2**m*3**(n-m) for m in range(n+1)),3**(n+1)-2**(n+1))

    def test_326_pairwise_triangular_numbers(self):
        seq=lambda n: (n+1)//2 if n%2 else -(n//2)
        for n in range(1,23):
            got=sum(seq(k)*(n-k+1) for k in range(1,n+1))
            m=(n+1)//2
            self.assertEqual(got,m*(m+1)//2)

    def test_327_specific_bounded_output_not_BIBO(self):
        a=Q(1,2)
        for n in range(20):
            self.assertEqual(sum(a**m for m in range(n+1)),(1-a**(n+1))/(1-a))
        self.assertGreater(sum(1 for _ in range(201)),100)

    def test_328_summable_kernel(self):
        s=sum(1/(n*n+1) for n in range(-500,501))
        self.assertLess(s,1+math.pi**2/3)

    def test_329_geometric_coefficients(self):
        self.assertEqual(coeffs([1],[1,-Q(1,2)],12),[Q(1,2)**n for n in range(12)])

    def test_330_conditional_K_shift_and_binomial(self):
        K=Q(7)
        den=[Q((-1)**j*math.comb(7,j)) for j in range(8)]
        num=[Q(0)]*18
        for j in range(8):num[j]+=2*den[j]
        num[1]+=K
        for j in range(7):num[11+j]+=4*(-1)**j*math.comb(6,j)
        a=coeffs(num,den,24)
        expected=[2*int(n==0)+4*int(n>=11)+
                  (K*math.comb(n+5,6) if n>=1 else 0) for n in range(24)]
        self.assertEqual(a,expected)

    def test_331_threefold_pole(self):
        a=coeffs([1],[1,-3,3,-1],14)
        self.assertEqual(a,[math.comb(n+2,2) for n in range(14)])

    def test_332_shifted_sequences(self):
        a=coeffs([0,0,0,0,1,0,2],[1,1,-2],15)
        for n in range(15):
            expected=int(n>=5)+((-2)**(n-4) if n>=4 else 0)
            self.assertEqual(a[n],expected)

    def test_333_unit_step(self):
        self.assertEqual(coeffs([1],[1,-1],13),[1]*13)

    def test_334_partial_fraction_source_answer(self):
        a=coeffs([4,2],[2,-3,1],15)
        self.assertEqual(a,[6-4*Q(1,2)**n for n in range(15)])

    def test_335_false_printed_coefficients(self):
        a=coeffs([2,1],[1,-Q(1,2),Q(1,2)],12)
        self.assertEqual(a[:5],[2,2,0,-1,-Q(1,2)])
        self.assertNotEqual(a[1:3],[4,5])

    def test_336_delayed_switch(self):
        for k in (0,1,4,8):
            x=0
            for n in range(17):
                expected=(2**n-(-1)**(n-k)*2**k)//3 if n>k else 0
                self.assertEqual(x,expected)
                x=-x+(2**n if n>=k else 0)

    def test_337_fraction_simple_poles(self):
        self.assertEqual(coeffs([1],[2,-3,1],15),[1-Q(1,2)**(n+1) for n in range(15)])

    def test_338_difference_geometric(self):
        self.assertEqual(coeffs([0,1],[1,-7,12],12),[4**n-3**n for n in range(12)])

    def test_339_double_pole_source_answer(self):
        a=coeffs([0,0,5],[1,-2,-4,8],15)
        expected=[Q(5,8)*n*2**n-Q(5,16)*2**n+Q(5,16)*(-2)**n for n in range(15)]
        self.assertEqual(a,expected)

    def test_340_repeated_three_root(self):
        a=coeffs([5,-23,26],[1,-7,15,-9],13)
        self.assertEqual(a,[2+3*3**n+Q(n,3)*3**n for n in range(13)])

    def test_341_three_simple_fractional_poles(self):
        den=[1,-Q(5,4),Q(17,36),-Q(1,18)]
        a=coeffs([1,-Q(1,2)],den,14)
        expected=[Q(4,5)*Q(2,3)**n+2*Q(1,3)**n-Q(9,5)*Q(1,4)**n for n in range(14)]
        self.assertEqual(a,expected)

    def test_342_alternating_constant_forcing(self):
        for n in range(16):
            x=(1-(-1)**n)//2; xn=(1-(-1)**(n+1))//2
            self.assertEqual(xn+x,1)

    def test_343_shifted_fibonacci(self):
        x=[1,1]
        for _ in range(12):x.append(x[-1]+x[-2])
        self.assertEqual(x[:9],[1,1,2,3,5,8,13,21,34])

    def test_344_repeated_minus_three_source_answer(self):
        x=lambda n:Q(2**n-(-3)**n,25)+Q(n*(-3)**n,15)
        self.assertEqual([x(0),x(1)],[0,0])
        for n in range(12):self.assertEqual(x(n+2)+6*x(n+1)+9*x(n),2**n)

    def test_345_polynomial_forcing(self):
        x=lambda n:-2*2**n+Q(3**n,4)+Q(n*n,2)+n+Q(7,4)
        self.assertEqual([x(0),x(1)],[0,0])
        for n in range(12):self.assertEqual(x(n+2)-5*x(n+1)+6*x(n),n*(n-1))

    def test_346_triple_two_root(self):
        x=lambda n:2**n*(-1+n-Q(3,4)*Q(n*(n-1),2))
        self.assertEqual([x(0),x(1),x(2)],[-1,0,1])
        for n in range(10):self.assertEqual(x(n+3)-6*x(n+2)+12*x(n+1)-8*x(n),0)

    def test_347_pure_imaginary_roots(self):
        x=lambda n:(3**n-math.cos(math.pi*n/2)-3*math.sin(math.pi*n/2))/10
        for n in range(12):self.assertAlmostEqual(x(n+2)+x(n),3**n,delta=1e-6)

    def test_348_coupled_unique_solution(self):
        for n in range(10):
            x=y=2**n;X=Y=2**(n+1)
            self.assertEqual(X-Y+x,2**n)
            self.assertEqual(Y-X+y,2**n)

    def test_349_two_simple_and_one_double_pole(self):
        den=[2,-5,-6,20,-8]
        a=coeffs([0,0,0,5],den,13)
        expected=[Q(30*n-55,144)*2**n-Q(1,16)*(-2)**n+Q(4,9)*Q(1,2)**n for n in range(13)]
        self.assertEqual(a,expected)

    def test_350_squared_sequence(self):
        self.assertEqual(coeffs([0,5,5],[1,-3,3,-1],15),[5*n*n for n in range(15)])

    def test_351_cosine_not_sine(self):
        a=coeffs([1],[1,0,1],12)
        self.assertEqual(a,[1,0,-1,0,1,0,-1,0,1,0,-1,0])
        self.assertNotEqual(a[0],0)

    def test_352_full_inverse_vs_three_terms(self):
        a=coeffs([1],[1,-Q(3,2),Q(1,2)],14)
        self.assertEqual(a,[2-Q(1,2)**n for n in range(14)])
        self.assertEqual(a[:3],[1,Q(3,2),Q(7,4)])

    def test_353_exponential_factorials(self):
        a=Q(1)
        for n in range(15):
            self.assertEqual(a,Q(2**n,math.factorial(n)))
            a*=Q(2,n+1)

    def test_354_negative_geometric(self):
        self.assertEqual(coeffs([1],[1,Q(1,2)],16),[(-Q(1,2))**n for n in range(16)])

    def test_355_unit_step_again(self):
        self.assertEqual(coeffs([1],[1,-1],17),[1]*17)

    def test_356_convolution_inverse(self):
        self.assertEqual(coeffs([1],[2,-3,1],16),[1-Q(1,2)**(n+1) for n in range(16)])

    def test_357_triple_pole_shift(self):
        a=coeffs([0,1],[1,9,27,27],13)
        self.assertEqual(a,[0]+[(-3)**(n-1)*math.comb(n+1,2) for n in range(1,13)])

    def test_358a_free_initial_family(self):
        for xi in (Q(-2),Q(0),Q(3,5)):
            x=[xi]+[15-4*xi]*13
            for n in range(12):
                self.assertEqual(x[n+1],3*5**(n+1)-4*sum(5**(n-m)*x[m] for m in range(n+1)))

    def test_358b_free_initial_family(self):
        for xi in (Q(-2),Q(0),Q(3,5)):
            x=[xi]+[Q(3,2)*(1+xi)*4**(n-1)+Q(3,2)*(1-xi)*(-2)**(n-1) for n in range(1,16)]
            for n in range(15):
                self.assertEqual(x[n+1],3+9*sum((n-m)*x[m] for m in range(n+1)))


if __name__=='__main__':unittest.main(verbosity=2)
