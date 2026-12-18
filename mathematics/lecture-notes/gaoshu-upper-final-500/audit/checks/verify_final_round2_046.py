"""第46批：独立重算 XZ037 的最佳仿射函数和选项。"""
from pathlib import Path
from itertools import product

import mpmath as mp
import sympy as sp


def main():
    x = sp.symbols("x", real=True)
    r = sp.real_root(sp.Rational(5, 4), 3)
    points = (-1, r, 2)
    assert -1 < r < 2
    # 三点交替符号的线性方程独立确定候选，先不使用题解的弦线。
    a, b, e = sp.symbols("a b e")
    solution = sp.solve([t**4-a*t-b-sign*e for t, sign in zip(points, (1,-1,1))], (a,b,e))
    expected = (5, 3-15*r/8, 3+15*r/8)
    assert all(sp.simplify(solution[v]-w)==0 for v,w in zip((a,b,e),expected))
    # 端点的正权组合消去任意仿射项，提供与优化变量无关的下界。
    left, right = (2-r)/3, (r+1)/3
    assert 0 < left < 1 and 0 < right < 1
    assert sp.simplify(left+right-1)==0
    assert sp.simplify(-left+2*right-r)==0
    assert sp.simplify(left+16*right-r**4-2*expected[2])==0
    assert sp.simplify(sp.diff(x**4-5*x,x).subs(x,r))==0
    t = sp.symbols("t", real=True)
    assert sp.trigsimp(sp.pi+t+sp.sin(sp.pi+t)-sp.pi-(t-sp.sin(t)))==0

    # 每条仿射线各自解驻点（而非采样网格近似最大值）。
    mp.mp.dps = 55
    rr=mp.root(mp.mpf(5)/4,3)
    bb=3-15*rr/8
    ee=3+15*rr/8
    def max_error(slope, intercept):
        t=mp.sign(slope)*mp.root(abs(slope)/4,3)
        candidates=[mp.mpf(-1),mp.mpf(2)]
        if -1<t<2: candidates.append(t)
        return max(abs(z**4-slope*z-intercept) for z in candidates)
    assert mp.almosteq(max_error(mp.mpf(5),bb), ee)
    assert mp.almosteq(max_error(mp.mpf(5),mp.mpf(6)), 2*ee)
    assert max_error(mp.mpf(0),mp.mpf(8))==8
    for da,db in product(range(-6,7), repeat=2):
        if da or db: assert max_error(5+mp.mpf(da)/9,bb+mp.mpf(db)/7)>ee
    src=(Path(__file__).resolve().parents[2]/"02-choice.tex").read_text()
    assert r"\textbf{XZ037：D}\quad 较难综合\quad\textit{弦线偏差的对称配平与唯一最优一次函数}" in src
    print("XZ037: exact alternation/weight certificate and 168 perturbed affine functions passed.")


if __name__ == "__main__":
    main()
