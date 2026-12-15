#!/usr/bin/env python3
"""Independent exact variable-delay neutral-lemma jump-kernel verification."""
import random
import unittest
from fractions import Fraction as F


class VariableDelayNeutralQA(unittest.TestCase):
    def test_original_lemma_lacks_required_jump_term(self):
        x={-2:F(0),-1:F(0),0:F(1),1:F(1)}
        v=F(1,2); phi=1-v
        old=(x[0]-x[-1])*v+x[-1]-v*x[0]-phi*x[-1]
        J=x[0]-x[-1]
        self.assertEqual(old,0)
        self.assertEqual(old+J,x[1])
        self.assertNotEqual(old,x[1])

    def test_alternating_delay_g_jump_indicator(self):
        g=lambda t:1+(t%2)
        self.assertTrue(all(g(t)!=g(t+1) for t in range(40)))
        self.assertEqual([g(t) for t in range(4)],[1,2,1,2])

    def test_corrected_identity_exact_random_cases(self):
        rng=random.Random(17)
        for trial in range(40):
            N=12
            a={t:F(rng.randrange(-2,3),7) for t in range(N)}
            b={t:F(rng.randrange(-2,3),9) for t in range(N)}
            c={t:F(rng.randrange(-2,3),8) for t in range(-1,N)}
            v={t:F(rng.choice([1,2,3]),6) for t in range(N)}
            g={t:rng.choice([1,2,3]) for t in range(N+1)}
            x={t:F(rng.randrange(-3,4),5) for t in range(-3,1)}
            for t in range(N):
                d=g[t]
                x[t+1]=a[t]*x[t]+b[t]*x[t-d]+c[t]*(x[t+1-d]-x[t-d])
            for t in range(N):
                yt=x[t]-c[t-1]*x[t-g[t]]
                ynext=x[t+1]-c[t]*x[t+1-g[t+1]]
                phi=c[t]-v[t]*c[t-1]
                J=c[t]*(x[t+1-g[t]]-x[t+1-g[t+1]])
                rhs=v[t]*yt+(a[t]-v[t])*x[t]+(b[t]-phi)*x[t-g[t]]+J
                self.assertEqual(ynext,rhs)

    def test_nontrivial_sufficient_jump_kernel_under_quarter(self):
        c=F(1,20);v=F(1,4)
        alpha=c+2*c/(1-v)
        self.assertEqual(alpha,F(11,60))
        self.assertLess(alpha,F(1,4))

    def test_extra_jump_kernel_is_zero_if_delay_is_constant(self):
        g=lambda t:2
        for t in range(100):
            chi=int(g(t+1)!=g(t))
            self.assertEqual(chi,0)

    def test_augmented_kernel_bound_contraction_for_example(self):
        cc=F(1,20); vv=F(1,4)
        cprev=cc
        for t in range(1,40):
            jump_sum=sum(2*cc*(vv**(t-1-r)) for r in range(t))
            beta=cprev+jump_sum
            self.assertLess(beta,F(1,4))

    def test_neutral_alternating_delay_has_uniform_decay(self):
        v=F(1,4);c=F(1,20);b=c*(1-v)
        x={-2:.2,-1:-.1,0:.3};H=max(abs(t) for t in x.values())
        for t in range(120):
            g=lambda k:1+k%2
            d=g(t)
            x[t+1]=float(v)*x[t]+float(b)*x[t-d]+float(c)*(x[t+1-d]-x[t-d])
        self.assertLess(max(abs(x[t]) for t in range(90,121)),1e-20)
        self.assertLessEqual(max(abs(x[t]) for t in range(0,121)),H)

    def test_initial_bound_for_neutral_mapping(self):
        c=F(1,20);M=F(1);H=F(2);alpha=F(1,4)
        B=(1+c)*M*H/(1-alpha)
        self.assertEqual(B,F(14,5))
        self.assertGreater(B,H)


    def test_nonlinear_neutral_7_2_47_real_example(self):
        import math
        v=F(1,4);c=F(1,20);L=F(1,100);E=F(1,200)
        phi=c*(1-v)
        conservative=c+(phi+L+E+2*c)/(1-v)
        self.assertEqual(conservative,F(19,75))
        self.assertLess(conservative,1)
        x={-2:.12,-1:-.07,0:.19}
        for t in range(110):
            d=1+(t%2)
            residual=.01*math.tanh(x[t])+.005*math.tanh(x[t-d])
            x[t+1]=.25*x[t]+.05*(x[t+1-d]-x[t-d])+residual
        self.assertLess(max(abs(x[t]) for t in range(90,111)),1e-20)


if __name__=='__main__':unittest.main(verbosity=2)
