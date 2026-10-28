#!/usr/bin/env python3
"""独立数学与源码静态回归：第2章《计数》，不代替逐图或XeLaTeX终审。"""
from __future__ import annotations

from math import comb, isclose, sqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "chapters/02-main.tex",
    "figures/ch02-hex-numbers.tex",
    "figures/ch02-kissing-circles.tex",
    "figures/ch02-calisson.tex",
    "figures/ch02-square-oblong.tex",
    "figures/ch02-line-regions.tex",
]


def triangular(n: int) -> int:
    return n * (n + 1) // 2


def tetrahedral(n: int) -> int:
    if n == 0:
        return 0
    return n * (n + 1) * (n + 2) // 6


def square_pyramidal(n: int) -> int:
    return n * (n + 1) * (2 * n + 1) // 6


def verify_math() -> None:
    assert [3 * n * n - 3 * n + 1 for n in range(1, 6)] == [
        1, 7, 19, 37, 61
    ]
    assert [n * (2 * n * n + 1) // 3 for n in range(1, 6)] == [
        1, 6, 19, 44, 85
    ]  # 挑战题2.9的八面体数（校核用途，不是原著给出的公式）
    for n in range(1, 51):
        h = n**3 - (n - 1)**3
        assert h == 3 * n * n - 3 * n + 1
        assert sum(k**3 - (k - 1)**3 for k in range(1, n + 1)) == n**3
        assert sum(k * k for k in range(1, n + 1)) == square_pyramidal(n)
        assert sum(k * (k + 1) for k in range(1, n + 1)) == (
            n * (n + 1) * (n + 2) // 3
        )
        assert sum(triangular(k) for k in range(1, n + 1)) == tetrahedral(n)
        assert sum(k * (3 * k - 1) // 2 for k in range(1, n + 1)) == (
            n * n * (n + 1) // 2
        )
        assert sum(k**3 for k in range(1, n + 1)) == triangular(n) ** 2
        assert sum(k * (n + 1 - k) for k in range(1, n + 1)) == tetrahedral(n)
        assert sum((2 * k - 1) * (n + 1 - k) for k in range(1, n + 1)) == (
            square_pyramidal(n)
        )
        assert square_pyramidal(n) == tetrahedral(n - 1) + tetrahedral(n)
        assert 4 * square_pyramidal(n) == tetrahedral(2 * n)
        assert 1 + sum(comb(n, j) for j in range(1, 4) if j <= n) == (
            n**3 + 5 * n + 6
        ) // 6
        assert 1 + n + comb(n, 2) == 1 + n * (n + 1) // 2
        assert sum(k * (k - 1) + 1 for k in range(1, n + 1)) == (
            n * (n - 1) * (n + 1) // 3 + n
        )
        # 第2.4题：T_n+(T_n+n)+...+(T_n+n(n-1))=n^3。
        assert sum(triangular(n) + k * n for k in range(n)) == n**3
    assert sum(k * (k - 1) + 1 for k in range(1, 25)) == 4624
    assert sum(k**3 for k in range(1, 7)) == 441
    assert [int(k * k / 4) for k in range(1, 11)] == [
        0, 1, 2, 4, 6, 9, 12, 16, 20, 25
    ]
    assert isclose(sqrt(2) * sqrt(2), 2.0)
    # 2.2.1卡利松图：菱形每条边均长1，短对角线长1。
    A, B, C, D = (-1, 0), (0, 0), (0.5, sqrt(3)/2), (-0.5, sqrt(3)/2)
    def length(a, b):
        return sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
    assert all(isclose(length(x, y), 1) for x, y in
               [(A, B), (B, C), (C, D), (D, A), (B, D)])


def verify_source() -> None:
    pieces = [ROOT / p for p in FILES]
    assert all(p.is_file() for p in pieces), "本章缺少TeX或TikZ文件"
    content = "\n".join(p.read_text(encoding="utf-8") for p in pieces)
    old_parts=["02-enumeration.tex","02-cubes.tex","02-cannonballs.tex","02-planes.tex"]
    boundary=re.findall(r"(?m)^% --- source: ([^\r\n]+) ---$", pieces[0].read_text(encoding="utf-8"))
    assert boundary==old_parts,(boundary,old_parts)
    for k in range(1, 6):
        assert f"\\tag{{2.{k}}}" in content, f"缺少公式(2.{k})"
    assert "\\chapter{计数}" in content
    assert all(f"\\item[\\textbf{{2.{k}.}}]" in content for k in range(1, 14))
    labels = re.findall(r"\\label\{([^}]+)\}", content)
    refs = re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", content)
    assert len(labels) == len(set(labels)), "存在重复label"
    assert set(refs).issubset(set(labels)), "存在未定义章节内引用"
    for env in ["figure", "equation", "aligned", "enumerate", "tikzpicture",
                "scope"]:
        assert content.count(r"\begin{" + env + "}") == content.count(
            r"\end{" + env + "}"
        ), f"环境 {env} 数量不平衡"
    assert len(re.findall(r"\\item\[\\textbf\{2\.\d+\.\}\]", content)) == 13
    assert "<escape>" not in content and "TODO" not in content


if __name__ == "__main__":
    verify_math()
    verify_source()
    print("第2章：数列与空间分割恒等式、13道挑战题及TeX静态检查通过")
