#!/usr/bin/env python3
# Reproducible standalone mathematics and source integrity spot-check.
# This is not a substitute for proof or visual PDF review.
from itertools import combinations, product
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent.parent
SETS = [
    set(values)
    for r in range(4)
    for values in combinations((0, 1, 2), r)
]

def delta(a, b):
    return a ^ b

def law_b(a, b, c):
    return delta(a, b) | c == delta(a | c, b - c)

def law_c(a, b, c):
    return delta(a, b) & c == delta(a & c, b & c)

def law_d(a, b, c):
    return delta(a | b, c) == delta(delta(a, c), b - a)

def law_e(a, b, c):
    return delta(delta(a, b), c) == delta(delta(a, c), a - b)

def main():
    for name, predicate in (
        ("3.37(b)", law_b), ("3.37(c)", law_c), ("3.37(d)", law_d)
    ):
        failures = [
            (a, b, c)
            for a, b, c in product(SETS, repeat=3)
            if not predicate(a, b, c)
        ]
        assert not failures, (name, failures[0])
        print(name, "checked on 512 triples of subsets")

    a, b, c = set(), {1}, set()
    assert not law_e(a, b, c)
    print("3.37(e) is false: A=empty, B={1}, C=empty")

    max_sum = sum(range(91, 101))
    assert max_sum == 955 and 2 ** 10 > max_sum + 1
    assert 6 + 23 + 46 + 73 + 90 == 30 + 44 + 73 + 91 == 238
    print("Proposition 3.19 pigeonhole bound and example verified")

    files = [HERE / "chapters" / f"ch03-{name}.tex"
             for name in ("1", "2", "3", "exercises")]
    for path in files:
        assert path.is_file(), path
    texts = [path.read_text(encoding="utf-8") for path in files]
    exercises = len(re.findall(r"\\begin\{qexercise\}", "".join(texts)))
    results = len(re.findall(
        r"\\begin\{(?:definition|example|proposition|theorem)\}",
        "".join(texts)
    ))
    assert exercises == 38, exercises
    assert results == 19, results
    print("Chapter three source: 38 exercises and 19 numbered results")

if __name__ == "__main__":
    main()
