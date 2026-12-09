#!/usr/bin/env python3
"""核对百条讲义结构与第083条有限区间；不是数学证明检查器。"""
from pathlib import Path
import re
from math import gcd
from fractions import Fraction

source = Path(__file__).with_name("main.tex").read_text(encoding="utf-8")
entries = re.findall(r"\\section\{判据 (\d+)", source)
assert entries == [f"{i:03d}" for i in range(1, 101)]
labels = re.findall(r"\\label\{([^}]+)\}", source)
assert len(labels) == len(set(labels))
assert set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", source)) <= set(labels)
for title in ("RH 推出判据", "判据推出 RH"):
    assert source.count(r"\paragraph{" + title + "}") == 100
assert source.count(r"\textbf{文献定位：}") == 100
assert r"\textbf{双向证明路线：}" not in source
assert source.count(r"\textbf{双向证明：}") == 100
assert not re.search(r"\\textbf\{双向证明（第[一二三四五]批修订）：\}", source)
locators = re.findall(r"\\noindent\\textbf\{文献定位：\} ([^\n]+)", source)
assert len(locators) == 100
assert all(r"\cite{" in line for line in locators)
for heading in re.findall(r"\\section\{判据 [^\n]+", source):
    assert "$" not in re.sub(r"\\texorpdfstring\{\$[^$]+\$\}\{[^}]+\}", "", heading), heading
stack = []
for op, name in re.findall(r"\\(begin|end)\{([^}]+)\}", source):
    if op == "begin":
        stack.append(name)
    else:
        assert stack and stack.pop() == name, name
assert not stack
# 主稿约定行内数学不跨行；该检查不替代 TeX 编译。
for number, line in enumerate(source.splitlines(), 1):
    assert len(re.findall(r"(?<!\\)\$", line)) % 2 == 0, number
bibkeys = re.findall(r"\\bibitem\{([^}]+)\}", source)
assert len(bibkeys) == len(set(bibkeys))
for group in re.findall(r"\\cite\{([^}]+)\}", source):
    assert set(group.split(",")) <= set(bibkeys), group

q, D, d, f3, p = 1, 1, 0, 1, 0
for n in range(1, 30):
    if n > 1:
        j = n - 1
        d = 2*j*d - 2*(-1)**j*D
        D *= 2*j
        g = gcd(q, n)
        p += int(g == 1)
        q = q//g*n
        f3 *= 2*n+3
    l = q.bit_length()-1
    assert p*p*(d*l-n*D) < f3, n
# Farey 平方偏差恒等式：分段积分与右边均为精确有理数。
for N in range(1, 31):
    fractions = sorted({Fraction(a, b) for b in range(1, N+1)
                        for a in range(b+1) if gcd(a, b) == 1})
    m = len(fractions)-1
    integral = sum(( (m*b-j)**3 - (m*a-j)**3 ) / (3*m)
                   for j, (a, b) in enumerate(zip(fractions, fractions[1:])))
    rhs = m * sum((r-Fraction(j, m))**2
                  for j, r in enumerate(fractions[1:], 1)) + Fraction(1, 3)
    assert integral == rhs, N

# Redheffer 行列式：独立的有理消元与 Möbius 递推交叉验证。
def determinant(A):
    A = [[Fraction(x) for x in row] for row in A]
    product = Fraction(1)
    for k in range(len(A)):
        pivot = next((i for i in range(k, len(A)) if A[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            product = -product
        v = A[k][k]
        product *= v
        for i in range(k+1, len(A)):
            ratio = A[i][k]/v
            for j in range(k+1, len(A)):
                A[i][j] -= ratio*A[k][j]
            A[i][k] = 0
    return product

mu = [0, 1]
for n in range(2, 21):
    mu.append(-sum(mu[d] for d in range(1, n) if n%d == 0))
for n in range(1, 21):
    R = [[int(j == 1 or j%i == 0) for j in range(1, n+1)]
         for i in range(1, n+1)]
    assert determinant(R) == sum(mu[1:n+1]), n
print("百条结构、引用、数学定界符、Matiyasevich 1..29、Farey 1..30、Redheffer 1..20 检查通过。")

