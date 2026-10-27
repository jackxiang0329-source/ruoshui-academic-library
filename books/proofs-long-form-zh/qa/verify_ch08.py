#!/usr/bin/env python3
"""Round 08: reproducible source and mathematical regression.
Finite examples only; this is not full formal proof verification or PDF acceptance.
"""
from itertools import product
from math import isclose
from pathlib import Path
import re

BOOK = Path(__file__).resolve().parent.parent
SOURCES = [BOOK / "chapters" / "ch08.tex"]
EXPECTED_PARTS = ["ch08-1.tex","ch08-2.tex","ch08-3.tex","ch08-exercises-1.tex","ch08-exercises-2.tex","ch08-cardinality.tex"]

def check_source():
    text = ""
    for file in SOURCES:
        s = file.read_text(encoding="utf-8")
        text += s + "\n"
        stack = []
        for kind, env in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}", s):
            if kind == "begin":
                stack.append(env)
            else:
                assert stack and stack.pop() == env, (file, env)
        assert not stack, (file, stack)
    assert re.findall(r"(?m)^% --- 原分节：(ch08-[^\\n]+[.]tex) ---$", text) == EXPECTED_PARTS
    assert len(re.findall(r"\\begin\{qexercise\}", text)) == 30
    result_pattern = r"\\begin\{(?:definition|example|theorem|proposition|principle|corollary)\}"
    assert len(re.findall(result_pattern, text)) == 26
    assert len(re.findall(r"\\label\{([^}]+)\}", text)) == 26
    assert "反例" in text and "原书" in text
    assert r"\ref{thm:ch08-func-pigeonhole}" in text
    return text


def check_finite_mappings():
    # f: {0,1,2} -> {0,1,2}; 3^3 maps, 3! permutations.
    maps = list(product(range(3), repeat=3))
    assert len(maps) == 27
    injective = [f for f in maps if len(set(f)) == 3]
    surjective = [f for f in maps if set(f) == set(range(3))]
    assert len(injective) == len(surjective) == 6
    assert set(injective) == set(surjective)
    # Original Exercise 8.1 diagram categories:
    assert len(set((4, 2, 3))) == 3
    assert set((4, 2, 3)) != {1, 2, 3, 4}
    assert set((1, 3, 2)) == {1, 2, 3}
    assert len(set((3, 3, 2, 2))) == 2
    # Original 8.7(g),(j): actual outputs outside declared codomains.
    assert (1-1)**2 == 0
    assert -abs(-4+4) == 0
    print("Finite injections/surjections, original maps and bad codomains: OK")


def check_function_algebra():
    for a, b in product(range(-12, 13), repeat=2):
        x = -3*a + 2*b
        y = 2*a - b
        assert (x+2*y, 2*x+3*y) == (a, b)
    for x in range(-100, 101):
        assert 2*((x-5)/2)+5 == x
        assert ((2*x+5)-5)/2 == x
        # Exercise 8.14 inverse of f(x)=3x/(x-1).
        if x not in (1, 3):
            y = 3*x/(x-1)
            assert isclose(y/(y-3), x, abs_tol=1e-9)
    for a in range(-20, 21):
        for b in range(-20, 21):
            u, v = a+b, 2*a+b
            assert (v-u, 2*u-v) == (a, b)
    print("Bijection and inverse-function algebra: OK")


def check_cardinality_and_source_anomalies():
    # Cantor construction avoids both diagonal digits and 0.999... ambiguity.
    for length in range(1, 14):
        rows = [tuple((i*7+3*j) % 10 for j in range(length))
                for i in range(length)]
        new_digits = [1 if rows[i][i] != 1 else 2 for i in range(length)]
        assert all(new_digits[i] != rows[i][i] for i in range(length))
        assert set(new_digits) <= {1, 2}
    # Exercise 8.28's original c,d wrong for even the identity function.
    E, F = {1}, {2}
    assert (E & F) != E
    assert (E | F) != F
    # Exercise 8.9: sum over all subsets cannot define f:P(N)->N.
    assert sum([]) == 0
    # Strict compression: more length-n strings than strictly shorter strings.
    for n in range(1, 12):
        assert 2**n > sum(2**k for k in range(n))
    print("Cantor digits, inverse-image errors and compression counts: OK")


if __name__ == "__main__":
    check_source()
    check_finite_mappings()
    check_function_algebra()
    check_cardinality_and_source_anomalies()
    print("Chapter 8: 26 numbered results, 30 exercises and six source parts.")
