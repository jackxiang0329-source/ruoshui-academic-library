#!/usr/bin/env python3
"""核对百条讲义结构与第083条有限区间；不是数学证明检查器。"""
from pathlib import Path
import re
import json
from math import gcd
from fractions import Fraction

source = Path(__file__).with_name("main.tex").read_text(encoding="utf-8")
entries = re.findall(r"\\section\{等价形式 (\d+)", source)
# 展示编号按阅读顺序连续；历史编号仍保留于标签及审校记录。
plan = json.loads(Path(__file__).with_name("chapter-plan.json").read_text(encoding="utf-8"))
assert entries == [f"{i:03d}" for i in range(1,101)]
number_map = json.loads(Path(__file__).with_name("number-map.json").read_text(encoding="utf-8"))
legacy = number_map["display_to_legacy"]
assert sorted(legacy) == list(range(1,101))
assert number_map["legacy_to_display"] == {str(n): i for i, n in enumerate(legacy, 1)}
assert [int(n) for n in re.findall(r"\\label\{rh:eq:(\d+)\}", source)] == legacy
assert len(plan["chapters"]) == 13
chapters = re.findall(r"\\chapter\{([^}]+)\}([\s\S]*?)(?=\\chapter\{|\\backmatter)", source)
assert len(chapters) == len(plan["chapters"])
for (name, body), expected in zip(chapters, plan["chapters"]):
    assert name == expected["title"], (name, expected["title"])
    assert [int(n) for n in re.findall(r"\\label\{rh:eq:(\d+)\}", body)] == expected["entries"], name
    assert [int(n) for n in re.findall(r"\\section\{等价形式 (\d+)", body)] == [number_map["legacy_to_display"][str(n)] for n in expected["entries"]], name
assert [(int(a), int(b)) for a,b in re.findall(r"\\hyperref\[rh:eq:(\d+)\]\{(\d+)\}", source)] == [(n,i) for i,n in enumerate(legacy,1)]
assert source.count(r"\begin{rhstatement}") == source.count(r"\end{rhstatement}") == 100
assert source.count(r"\hyperref[rh:eq:") == 100
assert r"\rhunchapter{前言}" in source
assert r"\rhunchapter{术语对照}" in source
assert r"\input{book-style.tex}" in source
# 历史前言中的“重构”等学术术语并非草稿标记。
assert r"\mainmatter" in source
assert not re.search(r"本稿|本专题|尚未独立|未重证|草稿|审校记录|待核|重新执行|本轮|重构|复跑", source.split(r"\mainmatter", 1)[1])
labels = re.findall(r"\\label\{([^}]+)\}", source)
assert len(labels) == len(set(labels))
assert set(re.findall(r"\\(?:eqref|ref|pageref)\{([^}]+)\}", source)) <= set(labels)
assert set(re.findall(r"\\hyperref\[([^]]+)\]", source)) <= set(labels)
for title in ("RH 推出判据", "判据推出 RH"):
    assert source.count(r"\paragraph{" + title + "}") == 100
assert source.count(r"\textbf{文献定位：}") == 100
assert r"\textbf{双向证明路线：}" not in source
assert source.count(r"\textbf{双向证明：}") == 100
assert not re.search(r"\\textbf\{双向证明（第[一二三四五]批修订）：\}", source)
locators = re.findall(r"\\noindent\\textbf\{文献定位：\} ([^\n]+)", source)
assert len(locators) == 100
assert all(r"\cite{" in line for line in locators)
for heading in re.findall(r"\\section\{等价形式 [^\n]+", source):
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

