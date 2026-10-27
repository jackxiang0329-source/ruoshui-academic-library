#!/usr/bin/env python3
"""Chapter 6 regression: finite checks and TeX source structure, not a proof assistant."""
from itertools import product
from pathlib import Path
from source_fragments import original_text, check_consolidated
import re

ROOT = Path(__file__).resolve().parent.parent
FILENAMES = ["ch06-1.tex", "ch06-2.tex", "ch06-3.tex",
             "ch06-tips.tex", "ch06-exercises.tex"]
FILES = [ROOT / "chapters" / filename for filename in FILENAMES]


def source_check():
    check_consolidated(6)
    texts = []
    for path in FILES:
        source = original_text(path.name)
        stack = []
        for kind, name in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}", source):
            if kind == "begin":
                stack.append(name)
            else:
                assert stack and stack.pop() == name, (path, name)
        assert not stack, (path, stack)
        texts.append(source)
    joined = "\n".join(texts)
    count = lambda env: len(re.findall(r"\\begin\{" + env + r"\}", joined))
    assert count("qexercise") == 11
    assert sum(count(env) for env in ("example", "proposition", "lemma")) == 7
    assert joined.count("题干缺失") == 5
    assert r"\dfrac12" in joined  # Original Exercise 6.8(c)
    return joined


def mathematics_check():
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23)
    for a, b in product(range(-25, 26), repeat=2):
        for p in primes:
            if (a*b) % p != 0:
                assert a % p != 0 and b % p != 0
        for n in range(1, 40):
            if (36*a - 36*b) % n != 0:
                assert 36 % n != 0

    for n in range(-100, 101):
        if (n*n) % 2:
            assert n % 2
        assert (n*n + n) % 2 == 0
        if n*n % 2 == 0:
            assert n % 2 == 0
        if n*n % 4 != 0:
            assert n % 2 != 0
        if (n*n - 1) % 8:
            assert n % 2 == 0
    for a in range(-41, 42, 2):
        for x in range(-100, 101):
            assert x*x + x - a*a != 0

    for x, y in product(range(-20, 21), repeat=2):
        assert (x**3 + x*y*y - y**3 - y*x*x) == (x-y)*(x*x+y*y)
        if x**3 + x*y*y <= y**3 + y*x*x:
            assert x <= y
    assert (2**2 + 2*2 + .5) > 0
    print("Integer, prime, modular and real-inequality test cases passed.")


if __name__ == "__main__":
    source_check()
    mathematics_check()
    print("Chapter 6: seven numbered results and eleven exercises checked.")
