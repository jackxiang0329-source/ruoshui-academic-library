#!/usr/bin/env python3
"""结构及有限整数回归；不是解析证明的机器验证。"""
from pathlib import Path
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
import re
import sys

root = Path(__file__).resolve().parent
tex = (root / "main.tex").read_text(encoding="utf-8")
bib = (root / "references.bib").read_text(encoding="utf-8")
labels = re.findall(r"\\label\{([^}]+)\}", tex)
assert len(labels) == len(set(labels))
assert set(re.findall(r"\\ref\{([^}]+)\}", tex)) <= set(labels)
keys = set(re.findall(r"@\w+\{([^,]+),", bib))
cites = {k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", tex) for k in group.split(",")}
assert cites == keys
stack = []
for typ, name in re.findall(r"\\(begin|end)\{([^}]+)\}", tex):
    if typ == "begin":
        stack.append(name)
    else:
        assert stack and stack.pop() == name, name
assert not stack
assert len(re.findall(r"\\chapter\{", tex)) == 5
assert Fraction("9.976") - (Fraction("15.355") + Fraction("4.4")) / 2 == Fraction("0.0985")

def factors(n):
    result = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            result.append(d)
            n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

checks = 0
for N in range(6, 2002, 2):
    A = [N-p for p in range(3, N-1, 2) if prime(p)]
    R = sum(len(factors(a)) <= 2 for a in A)
    total = 0
    E = 0
    for a in A:
        fs = factors(a)
        if any(q**10 <= N for q in fs):
            continue
        k = sum(q**3 <= N for q in set(fs))
        repeated = len(fs) != len(set(fs))
        Q = len(fs) == 3 and not repeated and k == 1
        w2 = 2-k-int(Q)-2*int(repeated)
        assert w2 <= 2*int(len(fs)<=2), (N,a)
        total += w2
        E += repeated
        checks += 1
    assert 2*R >= total, N
    zfloor = 1
    while (zfloor+1)**10 <= N:
        zfloor += 1
    assert E*zfloor <= N
    checks += 2
    for d in range(1, 32, 2):
        count = sum(a % d == 0 for a in A)
        assert count == sum(prime(p) and p%d==N%d for p in range(3,N-1,2))
        if gcd(d,N)>1:
            assert count <= 1
        checks += 1
print(f"通过：结构、书目、精确系数及有限回归 {checks} 项")
if "--log" in sys.argv:
    log = Path(sys.argv[sys.argv.index("--log")+1]).read_text(errors="replace")
    bad = r"undefined references|undefined citations|Citation .* undefined|Reference .* undefined|Missing character:|Overfull \\[hv]box|LaTeX Error|Rerun to get cross-references right"
    assert not re.search(bad, log, re.I), "编译日志存在待修问题"
    print("通过：最终 TeX 日志检查")
