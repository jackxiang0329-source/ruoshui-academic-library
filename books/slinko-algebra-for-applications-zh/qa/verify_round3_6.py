#!/usr/bin/env python3
"""Slinko, second edition: round 3/6 exact-arithmetic regression checks.

Source: original PDF physical pages 124-170, printed pp.112-159.
Scope is numerical examples/identities only; NOT general proof or PDF QA.
"""
from math import gcd, isqrt, lcm


def ec_add(P, Q, p, a):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if x1 != x2:
        m = (y2 - y1) * pow(x2 - x1, -1, p) % p
    else:
        m = (3*x1*x1+a) * pow(2*y1, -1, p) % p
    x3 = (m*m-x1-x2) % p
    y3 = (-y1+m*(x1-x3)) % p
    return x3, y3


def gf2_mul(f, g):
    z = 0
    while g:
        if g & 1:
            z ^= f
        f <<= 1
        g >>= 1
    return z


def gf2_divmod(f, g):
    assert g
    q = 0
    while f and f.bit_length() >= g.bit_length():
        t = f.bit_length()-g.bit_length()
        q ^= 1 << t
        f ^= g << t
    return q, f


def check():
    # §3.3.1 source printed p.113; discriminant & ECC example
    assert (-4*3**3 - 27*4**2) % 7 == 6
    assert (2**2 - (5**3+3*5+4)) % 7 == 0
    P, Q = (5, 0), (3, 10)
    assert ec_add(P, Q, 11, 0) == (6, 5)
    assert ec_add(Q, Q, 11, 0) == (3, 1)
    assert ec_add(P, P, 11, 0) is None
    assert [(-4*a**3-27*11**2) % 13 for a in (4, 6)] == [0, 3]

    # §3.3.2 exactly six points including infinity, p.122.
    points = [None] + [
        (x, y) for x in range(5) for y in range(5)
        if (y*y-x**3-2) % 5 == 0
    ]
    assert points == [None, (2, 0), (3, 2), (3, 3), (4, 1), (4, 4)]
    assert ec_add((2, 0), (3, 2), 5, 0) == (4, 1)
    assert ec_add((3, 2), (3, 2), 5, 0) == (3, 3)
    assert ec_add((4, 4), (4, 4), 5, 0) == (3, 2)
    assert [x*x % 7 for x in (1,2,3)] == [1,4,2]
    assert pow(61, 2, 103) == 13

    # §3.4.1 all four published message-encoding points are on the curve.
    p = 17487707
    pairs = [
        (1811261, 11301481), (2635241, 14638357),
        (1533350, 13487258), (1511282, 9580769),
    ]
    assert [x//10 for x,_ in pairs] == [181126,263524,153335,151128]
    assert all((y*y-(x**3+123*x+456)) % p == 0 for x,y in pairs)

    # §4.2 multiplicative group and element order.
    def order(a, p):
        t = a % p
        for i in range(1, p):
            if t == 1:
                return i
            t = t*a % p
        raise AssertionError("no order found")
    assert order(3, 7) == order(5, 7) == 6
    assert order(2, 17) == 8
    assert order(2, 13) == 12

    # §4.2.1 challenge exercises: target orders are divisors of source lcm.
    ordinary_orders = (183618, 131726, 127308)
    target = 1018264646281
    assert lcm(*ordinary_orders) % target == 0

    # §5.1.1 polynomial long division over F2 and §5.1.4 Euclid example.
    f = (1<<4)|(1<<3)|(1<<2)|1
    g = (1<<4)|(1<<2)|(1<<1)|1
    assert f ^ g == (1<<3)|(1<<1)
    assert gf2_divmod(f, g) == (1, (1<<3)|(1<<1))
    q, r = gf2_divmod(g, r := (1<<3)|(1<<1))
    assert (q, r) == (1<<1, (1<<1)|1)
    assert gf2_divmod((1<<3)|(1<<1), (1<<1)|1)[1] == 0
    assert gf2_mul(f, (1<<1)) ^ gf2_mul(g, (1<<1)|1) == (1<<1)|1

    # §5.1.7 source arithmetic erratum: lcm(f,g) = x^7+1, not
    # x^7+x^6+x^5+x^4+x^2+1 as printed.
    lcm_poly, rem = gf2_divmod(gf2_mul(f, g), (1<<1)|1)
    assert rem == 0 and lcm_poly == (1<<7)|1

    # §5.1.2 Lagrange interpolation over F5.
    assert [(4*x*x+3) % 5 for x in (1,2,3)] == [2,4,4]

    # Source exercise §4.3(3) transcribes an integer > stated modulus.
    elgamal_p = 112211293740262525327
    assert 1176253216713736656587021548404671132096 > elgamal_p

    print("Slinko round 3/6: selected exact arithmetic checks passed")


if __name__ == "__main__":
    check()
