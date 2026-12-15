#!/usr/bin/env python3
"""Raffoul 2025 source pp480--481, 489--505: Ch7 Ex7.1--7.5 math regressions."""
import unittest
from fractions import Fraction as Q


class RaffoulChapter7QA(unittest.TestCase):
    def test_701_correct_one_step_variation(self):
        x,a,v,ell=Q(2,3),Q(3,5),Q(1,4),Q(1,7)
        h=-v*x-a*x**3+ell
        self.assertEqual(v*x+h,-a*x**3+ell)

    def test_701_source_misprint_counterexample(self):
        x,a,v=Q(2),Q(3),Q(1,2)
        correct=-a*x**3
        printed=v*x+(v*x-a*x**3)
        self.assertNotEqual(correct,printed)
        self.assertEqual(printed-correct,2*v*x)

    def test_702_periodic_auxiliary_operator(self):
        a=[Q(1,3),Q(1,4)]
        v=[Q(1,5),Q(-1,6)]
        phi=[Q(3),Q(-2)]
        k=[Q(1,17),Q(1,19)]
        g=[Q(1,11),Q(-1,13)]
        def operator(t):
            D=1-v[(t-2)%2]*v[(t-1)%2]
            acc=Q(0)
            for r in range(t-2,t):
                H=(a[r%2]-v[r%2]+k[r%2])*phi[r%2]+g[r%2]
                prod=Q(1)
                for s in range(r+1,t):prod*=v[s%2]
                acc+=H*prod
            return acc/D
        for t in range(-3,5):self.assertEqual(operator(t+2),operator(t))

    def test_702_periodic_denominator_nonzero(self):
        self.assertEqual(1-Q(1)*Q(1),0)
        self.assertNotEqual(1-Q(1,5)*Q(-1,6),0)

    def test_703_classical_contraction_constant(self):
        a,k,T=Q(1,2),Q(1,8),2
        bound=k*(1+a)/(1-a**T)
        self.assertEqual(bound,Q(1,4))
        self.assertLess(bound,1)

    def test_704_auxiliary_contraction_constant(self):
        a,v,k=Q(1,10),Q(1,10),Q(1,100)
        conservative=(abs(a)+abs(v)+k)*(1+abs(v))/(1-v*v)
        self.assertLess(conservative,1)

    def test_705_delay_variation_of_constants(self):
        a,b,v,K=Q(1,5),Q(1,4),Q(1,2),2
        xs={-2:Q(1),-1:Q(-2),0:Q(3)}
        for t in range(14):xs[t+1]=a*xs[t]+b*xs[t-K]
        for t in range(1,15):
            formula=xs[0]*v**t+sum(((a-v)*xs[r]+b*xs[r-K])*v**(t-1-r)
                                      for r in range(t))
            self.assertEqual(xs[t],formula)

    def test_705_window_K_plus_one_contraction(self):
        a,b,K=Q(1,5),Q(1,4),2
        q=abs(a)+abs(b)
        xs={-2:Q(1),-1:Q(-2),0:Q(3)}
        for t in range(30):xs[t+1]=a*xs[t]+b*xs[t-K]
        def M(t):return max(abs(xs[j]) for j in range(t-K,t+1))
        for t in range(20):self.assertLessEqual(M(t+K+1),q*M(t))

    def test_705_delay_absent_assumptions_can_expand(self):
        x=Q(1,100)
        for _ in range(8):x*=2
        self.assertEqual(x,Q(256,100))


if __name__ == "__main__":
    unittest.main(verbosity=2)
