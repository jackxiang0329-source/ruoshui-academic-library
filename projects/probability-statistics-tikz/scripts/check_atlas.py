#!/usr/bin/env python3
"""Check the atlas source inventory and the numerical examples used in its labels."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import asin, comb, erf, exp, factorial, gamma, isclose, log, pi, sqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COUNT = 100
main = (ROOT / "main.tex").read_text(encoding="utf-8")
references = re.findall(r"(?m)^\\ProbFigure\{([^{}]+)\}", main)
labels = re.findall(r"(?m)^\\ProbFigure.+\}\{([^{}]+)\}$", main)
assert [int(name.split("-")[0]) for name in references] == list(range(1, EXPECTED_COUNT + 1))
assert len(labels) == len(set(labels)) == EXPECTED_COUNT
assert sorted(path.stem for path in (ROOT / "figures").glob("*.tex")) == references
for name in references:
    source = (ROOT / "figures" / f"{name}.tex").read_text(encoding="utf-8")
    assert source.count(r"\begin{tikzpicture}") == source.count(r"\end{tikzpicture}") == 1, name
    assert source.count(r"\begin{scope}") == source.count(r"\end{scope}"), name
    assert source.count("{") == source.count("}"), name
    assert r"\includegraphics" not in source, name

dice = range(1, 7)
dice_outcomes = list(product(dice, repeat=2))
sum_seven = {(i, j) for i, j in dice_outcomes if i + j == 7}
assert sum_seven == {(i, 7 - i) for i in dice}
assert F(len(sum_seven), len(dice_outcomes)) == F(1, 6)  # 001

# 002: the four membership regions of the Venn diagram.
memberships = list(product((False, True), repeat=2))
assert [a and b for a, b in memberships] == [False, False, False, True]
assert [a or b for a, b in memberships] == [False, True, True, True]

coins = ["".join(word) for word in product("HT", repeat=3)]
assert set(coins) - {word for word in coins if "H" in word} == {"TTT"}
assert F(sum("H" in word for word in coins), len(coins)) == F(7, 8)  # 003
numbers = range(1, 13)
even = {n for n in numbers if n % 2 == 0}
multiples_of_three = {n for n in numbers if n % 3 == 0}
assert even & multiples_of_three == {6, 12}
assert tuple(map(len, (even - multiples_of_three, even & multiples_of_three,
                       multiples_of_three - even))) == (4, 2, 2)
assert F(len(even | multiples_of_three), 12) == F(2, 3)  # 004
draws = list(permutations("ABC", 2))
assert Counter(first for first, _ in draws) == {"A": 2, "B": 2, "C": 2}
assert F(1, len(draws)) == F(1, 6)  # 005
triangle = ((0, 0), (1, 0), (0, 1))
area = abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in
               zip(triangle, triangle[1:] + triangle[:1]))) * F(1, 2)
assert area == F(1, 2)  # 006

A = {n for n in dice if n % 2 == 1}
B = {n for n in dice if n >= 4}
assert A & B == {5} and F(len(A & B), len(B)) == F(1, 3)  # 007
urn = "RRRBB"
paths = Counter(urn[i] + urn[j] for i, j in permutations(range(len(urn)), 2))
assert paths == {"RR": 6, "RB": 6, "BR": 6, "BB": 2}
assert F(3, 5) * F(2, 4) == F(paths["RR"], sum(paths.values())) == F(3, 10)  # 008
priors = (F(3, 5), F(2, 5))
likelihoods = (F(1, 5), F(1, 2))
joint = tuple(p * l for p, l in zip(priors, likelihoods))
assert sum(priors) == 1 and joint == (F(3, 25), F(1, 5))
assert sum(joint) == F(8, 25)  # 009
posterior = tuple(p / sum(joint) for p in joint)
assert posterior == (F(3, 8), F(5, 8)) and sum(posterior) == 1  # 010
assert tuple(6 * p for p in (priors[0], posterior[0])) == (F(18, 5), F(9, 4))
cells = list(product(range(10), range(2)))
A = {(i, j) for i, j in cells if i < 6}
B = {(i, j) for i, j in cells if j < 1}
assert F(len(A & B), len(cells)) == F(len(A), len(cells)) * F(len(B), len(cells)) == F(3, 10)  # 011
assert not ({1} & {2}) and F(1, 6) ** 2 == F(1, 36)  # 012

coin_counts = Counter(word.count("H") for word in product("HT", repeat=2))
assert coin_counts == {0: 1, 1: 2, 2: 1}  # 013
assert (1 - F(3, 10), F(3, 10)) == (F(7, 10), F(3, 10))  # 014
binomial = tuple(F(comb(5, k), 32) for k in range(6))
assert binomial == tuple(F(k, 32) for k in (1, 5, 10, 10, 5, 1))
assert sum(binomial) == 1 and [k for k, p in enumerate(binomial) if p == max(binomial)] == [2, 3]  # 015
hypergeom = tuple(F(comb(3, k) * comb(5, 3 - k), comb(8, 3)) for k in range(4))
assert hypergeom == tuple(F(k, 56) for k in (10, 30, 15, 1))
subsets = Counter(sum(i < 3 for i in group) for group in combinations(range(8), 3))
assert tuple(F(subsets[k], sum(subsets.values())) for k in range(4)) == hypergeom  # 016
p = F(1, 3)
geometric = [p * (1 - p) ** (k - 1) for k in range(1, 6)]
assert geometric[:2] == [F(1, 3), F(2, 9)] and 1 - sum(geometric) == F(2, 3) ** 5  # 017

# 018--021: Poisson probabilities and discrete/mixed distribution functions.
poisson_weights = [F(2**k, factorial(k)) for k in range(9)]
assert [k for k, w in enumerate(poisson_weights) if w == max(poisson_weights)] == [1, 2]
assert all(poisson_weights[k+1] / poisson_weights[k] == F(2, k+1) for k in range(8))
assert F(2, 9) < 1  # All later consecutive ratios are smaller still.

plot_values = (ROOT / "figures/019-poisson-binomial-approximation.tex").read_text()
plot_rows = re.search(r"\\foreach \\k/\\c/\\d in \{([^}]+)\}", plot_values)[1]
for row in plot_rows.split(","):
    k, coefficient, divisor = row.split("/")
    k = int(k)
    assert F(coefficient) == comb(20, k) * F(1, 10) ** k
    assert int(divisor) == factorial(k)
binomial_20 = [comb(20, k) * F(1, 10)**k * F(9, 10)**(20-k) for k in range(21)]
assert sum(binomial_20) == 1 and sum(k * p for k, p in enumerate(binomial_20)) == 2
assert round(float(binomial_20[0]), 4) == 0.1216 and round(exp(-2), 4) == 0.1353

jumps = [F(coin_counts[k], 4) for k in range(3)]
assert tuple(sum(jumps[:k]) for k in range(4)) == (0, F(1, 4), F(3, 4), 1)
atom, mixed_slope = F(3, 10), F(7, 20)
assert atom + 2 * mixed_slope == 1 and mixed_slope * 2 == 1 - atom

# 022--024: density normalization, interval probability and accumulation.
assert F(3, 4)**2 - F(1, 4)**2 == F(1, 2)
assert F(1, 2)**2 == F(1, 4)
assert (3-1) * F(1, 2) == 1
assert F(2-1, 3-1) == F(1, 2)

# 025--030: named continuous distributions.
tail = exp(-2)
plotted_area = exp(-2) - exp(-2*3.05)
assert 0 < plotted_area < tail and round(tail, 4) == 0.1353
assert isclose(plotted_area + exp(-2*3.05), tail)
for s, t in ((0, 0), (1, 2), (.5, 3)):
    assert isclose(exp(-(s+t)) / exp(-s), exp(-t))
standard_peak = 1 / sqrt(2*pi)
assert isclose(1 / (2*sqrt(2*pi)), standard_peak/2)
assert round(erf(1/sqrt(2)), 4) == 0.6827
assert [(x-10)/2 for x in (8, 10, 12)] == [-1, 0, 1]
assert factorial(2)/2 == 1  # Integral of x^2 e^{-x}/2 on [0, infinity).
assert [x*(2-x) for x in (1, 2, 3)] == [1, 0, -3]  # Signs of Gamma(3,1) density derivative.

# 031--034: support, mass preservation, both inverse branches, and quantiles.
assert [2*x+1 for x in (0, 1)] == [1, 3]
assert (3-1) * F(1, 2) == 1
for y in (F(1, 4), F(1, 2), F(3, 4)):
    assert isclose(exp(-2*(-log(float(y)))), float(y**2))
for root in (F(1, 4), F(1, 2), F(3, 5)):
    y = root**2
    assert (-root)**2 == root**2 == y
    assert (root - (-root))*F(1, 2) == root
for u in (F(1, 4), F(1, 2), F(3, 4)):
    quantile = -.5*log(1-u)
    assert isclose(1-exp(-2*quantile), u)
assert isclose(-.5*log(1-F(3, 4)), log(2))


# 035--040: count joint outcomes, sum rows/columns, and normalize.
assert F(sum(y > x for x, y in dice_outcomes), len(dice_outcomes)) == F(5, 12)
joint_table = ((F(1, 4), F(1, 8)), (F(1, 8), F(1, 2)))
marginal_x = tuple(map(sum, joint_table))
marginal_y = tuple(map(sum, zip(*joint_table)))
assert marginal_x == marginal_y == (F(3, 8), F(5, 8))
assert sum(marginal_x) == sum(marginal_y) == 1
assert (0, joint_table[0][0], sum(joint_table[0])) == (0, F(1, 4), F(3, 8))
conditional_rows = tuple(tuple(p/m for p in row) for row, m in zip(joint_table, marginal_x))
assert conditional_rows == ((F(2, 3), F(1, 3)), (F(1, 5), F(4, 5)))
independent = tuple(tuple(px * py for py in (F(1, 2), F(1, 2))) for px in (F(2, 3), F(1, 3)))
assert independent == ((F(1, 3), F(1, 3)), (F(1, 6), F(1, 6)))
uniform = ((F(1, 4), F(1, 4)), (F(1, 4), F(1, 4)))
diagonal = ((F(1, 2), 0), (0, F(1, 2)))
assert uniform != diagonal
for table in (uniform, diagonal):
    assert tuple(map(sum, table)) == tuple(map(sum, zip(*table))) == (F(1, 2), F(1, 2))

# 041--047: integrate over the triangular support, then check conditioning.
assert 2 * area == 1
rectangle_area = F(1, 2) * F(3, 4)
removed_area = F(1, 2) * (F(1, 2) + F(3, 4) - 1)**2
polygon = ((0, 0), (F(1, 2), 0), (F(1, 2), F(1, 2)), (F(1, 4), F(3, 4)), (0, F(3, 4)))
twice_polygon_area = sum(x1*y2 - x2*y1 for (x1, y1), (x2, y2) in
                         zip(polygon, polygon[1:] + polygon[:1]))
assert 2*(rectangle_area - removed_area) == twice_polygon_area == F(11, 16)

for x, length, height in ((F(1, 4), F(3, 4), F(4, 3)), (F(3, 4), F(1, 4), 4)):
    assert length == 1-x and 2 / (2*length) == height and length*height == 1
assert F(1, 2) * 2 == 1  # area under the marginal density
threshold = F(3, 5)
assert (1-threshold)**2 == F(4, 25)
assert 2*threshold > 1 and (1-threshold)**4 > 0
# A diagonal of the unit square is covered by n squares of total area 1/n.
for n in (2, 10, 100):
    assert n*F(1, n)**2 == F(1, n)

# 048--051: extremal events and convolution.
for t in (0, F(3, 5), 1):
    assert 2*t-t*t == 1-(1-t)**2
    assert 0 <= t*t <= 1-(1-t)**2 <= 1
sums = Counter(x+y for x, y in product(range(2), range(3)))
assert sums == {0: 1, 1: 2, 2: 2, 3: 1}
assert F(sums[2], sum(sums.values())) == F(1, 3)
for s in (0, F(2, 3), 1, F(29, 20), 2, 3):
    overlap = max(0, min(1, s) - max(0, s-1))
    assert overlap == max(0, min(s, 2-s))
assert F(1, 2) * 2 * 1 == 1  # area under the convolution density


# 052--057: weighted moments, including linearity and conditional expectation.
def mean(values, probabilities):
    return sum(x*p for x, p in zip(values, probabilities))


def variance(values, probabilities):
    mu = mean(values, probabilities)
    return sum((x-mu)**2*p for x, p in zip(values, probabilities))


half_weights = (F(1, 2), F(1, 2))
third_weights = (F(1, 3),) * 3
assert mean((0, 2), (F(1, 4), F(3, 4))) == F(3, 2)
assert F(1, 4)*F(3, 2) == F(3, 4)*F(1, 2)
assert F(2, 3)*(1**3-0**3) == F(2, 3)  # integral of 2x²
assert mean((1, 1), half_weights) == 2*mean((0, 1), half_weights) == 1
assert mean((-1, 1), half_weights) == mean((-2, 2), half_weights) == 0
assert (variance((-1, 1), half_weights), variance((-2, 2), half_weights)) == (1, 4)
assert mean((-1, 1, 3), third_weights) == 1
assert variance((-1, 1, 3), third_weights) == 4*variance((-1, 0, 1), third_weights) == F(8, 3)
conditional_means = tuple(row[1] for row in conditional_rows)
assert mean(conditional_means, marginal_x) == marginal_y[1] == F(5, 8)

# 058--062: centered products, correlation, and the variance decomposition.
mu_x, mu_y = marginal_x[1], marginal_y[1]
covariance = sum((x-mu_x)*(y-mu_y)*joint_table[x][y] for x, y in product(range(2), repeat=2))
assert covariance == joint_table[1][1]-mu_x*mu_y == F(7, 64)
var_x = variance((-2, -1, 1, 2), (F(1, 4),)*4)
assert var_x == F(5, 2) and (var_x/var_x, -var_x/var_x) == (1, -1)
assert mean((-1, 0, 1), third_weights) == mean(tuple(x**3 for x in (-1, 0, 1)), third_weights) == 0
assert F(1, 3)*F(1, 3) != F(1, 3)  # P(X=0)P(Y=0) differs from the joint probability.
for sign, expected in ((1, 4), (-1, 0)):
    assert 1+1+2*sign == variance((-(1+sign), 1+sign), half_weights) == expected
within = mean(tuple(p*(1-p) for p in conditional_means), marginal_x)
between = variance(conditional_means, marginal_x)
assert within == F(176, 960) and between == F(49, 960)
assert within + between == mu_y*(1-mu_y) == F(15, 64)

# 063--068: probability bounds, binomial tails, and continuity correction.
assert all(F(int(x >= 2)) <= x/2 for x in (F(0), F(1), F(2), F(5)))
weights = (F(1, 8), F(3, 4), F(1, 8))
assert mean((-2, 0, 2), weights) == 0 and variance((-2, 0, 2), weights) == 1
assert weights[0]+weights[2] == F(1, 4)
for n, display in ((10, "0.1094"), (20, "0.0414"), (40, "0.0064")):
    tail = sum(F(comb(n, k), 2**n) for k in range(n+1)
               if abs(F(k, n)-F(1, 2)) > F(1, 5))
    assert f"{float(tail):.4f}" == display
    assert tail <= F(1, 4)/(n*F(1, 5)**2)
path_source = (ROOT / "figures/066-bernoulli-running-mean.tex").read_text()
observations = re.findall(r"Bernoulli observations: ([01]+)", path_source)
coordinates = re.findall(r"plot coordinates \{([^}]+)\}", path_source)
assert len(observations) == len(coordinates) == 2
for bits, series in zip(observations, coordinates):
    assert len(bits) == 80
    expected = " ".join(f"({n},{bits[:n].count('1')/n:.6f})" for n in range(1, 81))
    assert series == expected
clt_source = (ROOT / "figures/067-clt-standardized-binomial.tex").read_text()
clt_panels = re.findall(r"\\begin\{scope\}(.+?)\\end\{scope\}", clt_source, re.S)
assert len(clt_panels) == 2
for n, panel in zip((6, 36), clt_panels):
    probabilities = [comb(n,k)*F(1,3)**k*F(2,3)**(n-k) for k in range(n+1)]
    assert sum(probabilities) == 1
    assert mean(range(n+1), probabilities) == F(n, 3)
    assert variance(range(n+1), probabilities) == F(2*n, 9)
    sigma = sqrt(2*n/9)
    expected_bars = []
    plotted_mass = F(0)
    for k, probability in enumerate(probabilities):
        center = (k-n/3)/sigma
        height = float(probability)*sigma
        if height >= .00004:
            expected_bars.append((f"{center-.5/sigma:.6f}", f"{center+.5/sigma:.6f}", f"{height:.6f}"))
            plotted_mass += probability
    bars = re.findall(r"\((-?[\d.]+),0\) rectangle \((-?[\d.]+),([\d.]+)\)", panel)
    assert bars == expected_bars
    assert 1-plotted_mass < F(1, 50000)
exact = sum(F(comb(40,k), 2**40) for k in range(17, 24))
normal = erf(3.5/sqrt(20))
uncorrected = erf(3/sqrt(20))
assert f"{float(exact):.4f}" == "0.7318"
assert f"{normal:.4f}" == "0.7316" and f"{uncorrected:.4f}" == "0.6572"
assert abs(float(exact) - normal) < abs(float(exact) - uncorrected)

# 069--071: pushforward law, normal standard error, and residual degrees of freedom.
samples = list(product((0, 1), repeat=2))
sample_mean_counts = Counter(F(sum(s), 2) for s in samples)
assert sample_mean_counts == {F(0): 1, F(1, 2): 2, F(1): 1}
assert [sqrt(4/n) for n in (4, 16)] == [1, .5]
for n in (4, 16):
    scale = sqrt(4/n)
    assert isclose(1/(scale*sqrt(2*pi)), sqrt(n)/(2*sqrt(2*pi)))
for vector in ((1, 0, -1), (0, -1, 1)):
    assert sum(vector) == 0
# The first two coordinates of the two directions form an invertible diagonal matrix.
assert 1*(-1) != 0

# 072--074: closed forms for the distribution examples.
def chi_squared_even_cdf(x, df):
    """Finite gamma sum for positive x and positive even degrees of freedom."""
    half = x/2
    return 1-exp(-half)*sum(half**k/factorial(k) for k in range(df//2))

def chi_squared_even_density(x, df):
    half = x/2
    return exp(-half)*half**(df//2-1)/(2*factorial(df//2-1))

for x in (0, 1, 4, 12):
    assert isclose(chi_squared_even_density(x, 2), .5*exp(-x/2))
    assert isclose(chi_squared_even_density(x, 6), x*x*exp(-x/2)/16)
u = 3/sqrt(3**2+3)
t3_tail = 1 - 2*(asin(u)+u*sqrt(1-u*u))/pi
normal_tail = 1-erf(3/sqrt(2))
assert f"{t3_tail:.5f}" == "0.05767" and f"{normal_tail:.5f}" == "0.00270"
# For F(4,8), transform B~Beta(2,4) by x=2B/(1-B).
for x in (.1, .4, 1, 5):
    beta_coordinate = x/(x+2)
    jacobian = 2/(x+2)**2
    assert isclose(20*beta_coordinate*(1-beta_coordinate)**3*jacobian, 5*x/(1+x/2)**6)
mode = F(2, 5)
assert 1/mode - 3/(1+mode/2) == 0

# 075--079: exact moments, likelihood and consistency by direct enumeration.
theta = F(1)
for values, bias, spread, mse in (
        ((0, 2), 0, 1, 1),
        ((F(5, 4), F(7, 4)), F(1, 2), F(1, 16), F(5, 16))):
    weights = (F(1, 2), F(1, 2))
    assert mean(values, weights)-theta == bias
    assert variance(values, weights) == spread
    assert mean([(v-theta)**2 for v in values], weights) == mse == spread+bias**2
residual_sums = [sum((v-F(sum(sample), 2))**2 for v in sample) for sample in samples]
assert Counter(residual_sums) == {F(0): 2, F(1, 2): 2}
assert sum(residual_sums)/4 == F(1, 4)
assert sum(residual_sums)/8 == F(1, 8)
assert 1/F(2) == F(1, 2)
p_hat = F(3, 5)
assert 3/p_hat - 2/(1-p_hat) == 0
assert p_hat**3*(1-p_hat)**2 == F(3456, 100000)
p = F(7, 10)
for n in (2, 5, 10, 25, 50):
    masses = [comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    assert sum(masses) == 1
    estimates = [F(k,n) for k in range(n+1)]
    smoothed = [F(k+1,n+2) for k in range(n+1)]
    assert mean([(e-p)**2 for e in estimates], masses) == F(21, 100)/n
    assert mean([(e-p)**2 for e in smoothed], masses) == (n*F(21, 100)+F(16, 100))/(n+2)**2

# 080--084: pivot probabilities, interval endpoints, and graphical coverage.
z = 1.959963984540054
assert isclose(erf(z/sqrt(2)), .95, abs_tol=1e-13)
assert [f"{10+sign*z*4/sqrt(16):.2f}" for sign in (-1, 1)] == ["8.04", "11.96"]
t8 = 2.306004135204166
u = t8/sqrt(8+t8**2)
def t8_integral(u):
    return u - u**3 + 3*u**5/5 - u**7/7
assert isclose(t8_integral(u)/t8_integral(1), .95, abs_tol=1e-11)
assert [f"{10+sign*t8*2/sqrt(9):.3f}" for sign in (-1, 1)] == ["8.463", "11.537"]
assert [f"{10+sign*z*2/sqrt(9):.4f}" for sign in (-1, 1)] == ["8.6934", "11.3066"]
q_low, q_high = 2.17973, 17.53455
assert isclose(chi_squared_even_cdf(q_low, 8), .025, abs_tol=4e-8)
assert isclose(chi_squared_even_cdf(q_high, 8), .975, abs_tol=4e-8)
assert 8/q_high < 8/q_low
chi_figure = (ROOT / "figures/082-chi-square-variance-interval.tex").read_text()
plots = re.findall(r"plot coordinates \{([^}]+)\}", chi_figure)
assert len(plots) == 2
for coordinates in plots:
    data = [(float(x), float(y)) for x,y in re.findall(r"\(([\d.]+),([\d.]+)\)", coordinates)]
    assert len(data) >= 75 and all(a[0] < b[0] for a,b in zip(data, data[1:]))
    for x,y in data:
        assert isclose(y, chi_squared_even_density(x, 8), abs_tol=1e-7), (x,y)
coverage_figure = (ROOT / "figures/083-repeated-confidence-interval-coverage.tex").read_text()
rows = re.search(r"\\row/\\center in \{([^}]+)\}", coverage_figure).group(1).split(",")
centers = [F(row.split("/")[1]) for row in rows]
assert len(centers) == 10
assert [i for i,c in enumerate(centers, 1) if abs(c) > F(196, 100)] == [3, 8]
assert [f"{z*4/sqrt(n):.3f}" for n in (25, 100, 400)] == ["1.568", "0.784", "0.392"]

# 085--090: normal critical values, error probabilities and power.
def normal_cdf(x):
    return (1+erf(x/sqrt(2)))/2

c = 1.6448536269514722
assert isclose(normal_cdf(c), .95, abs_tol=1e-13)
assert isclose(2*(1-normal_cdf(z)), .05, abs_tol=1e-13)
assert f"{1-normal_cdf(2.20):.4f}" == "0.0139"
assert f"{normal_cdf(c-2.5):.3f}" == "0.196"
power_figure = (ROOT / "figures/088-power-as-function-of-effect.tex").read_text()
power_plot = re.search(r"plot coordinates \{([^}]+)\}", power_figure).group(1)
for x, y in re.findall(r"\(([\d.]+),([\d.]+)\)", power_plot):
    assert f"{normal_cdf(float(x)-c):.6f}" == y
assert normal_cdf(c-c) == .5
for cut, alpha, beta in (
        (1.282, "0.100", "0.112"), (1.645, "0.050", "0.196"),
        (2.326, "0.010", "0.431")):
    assert f"{1-normal_cdf(cut):.3f}" == alpha
    assert f"{normal_cdf(cut-2.5):.3f}" == beta
power_bar_source = (ROOT / "figures/090-power-and-sample-size.tex").read_text()
bars = re.search(r"in \{([^}]+)\}", power_bar_source.split(r"\foreach \x/\n")[1]).group(1)
for i, bar in enumerate(bars.split(","), 1):
    index, sample_size, height, label = bar.split("/")
    expected = normal_cdf(.3*sqrt(int(sample_size))-c)
    assert int(index) == i
    assert f"{expected:.6f}" == height and f"{expected:.3f}" == label

# 091--094: integrate symmetric t densities independently of the displayed rounding.
def t_two_sided(statistic, df):
    density_factor = gamma((df+1)/2)/(sqrt(df*pi)*gamma(df/2))
    def density(x):
        return density_factor*(1+x*x/df)**(-(df+1)/2)
    steps = 1024
    step = abs(statistic)/steps
    weighted_sum = density(0)+density(abs(statistic))
    weighted_sum += sum((4 if k % 2 else 2)*density(k*step) for k in range(1,steps))
    return 1-2*step*weighted_sum/3

assert f"{t_two_sided(2*sqrt(10)/3,9):.4f}" == "0.0643"
assert isclose(t_two_sided(2.2621571628540993,9), .05, abs_tol=1e-10)
assert isclose(gamma(5)/(sqrt(9*pi)*gamma(4.5)), .3880349, abs_tol=1e-8)
a, b = F(4,10), F(9,12)
welch_df = (a+b)**2/(a*a/9+b*b/11)
assert f"{float(welch_df):.2f}" == "19.19"
assert f"{t_two_sided(3/sqrt(a+b),welch_df):.4f}" == "0.0114"
before, after = (8,9,11,8,10), (9,11,13,10,13)
differences = [y-x for x,y in zip(before,after)]
assert differences == [1,2,2,2,3]
assert sum(differences)/5 == 2
assert sum((d-2)**2 for d in differences)/4 == .5
assert f"{t_two_sided(sqrt(40),4):.4f}" == "0.0032"
assert abs(10-8)/(2/3) > t8 > abs(10-9)/(2/3)

# 095--096: Pearson sum and upper tail from the chi-square CDF.
observed = (18,24,26,32)
contributions = [F((o-25)**2,25) for o in observed]
assert sum(observed) == 100
assert contributions == [F(49,25),F(1,25),F(1,25),F(49,25)]
assert sum(contributions) == 4
def chi_three_tail(x):
    return 1-erf(sqrt(x/2))+sqrt(2*x/pi)*exp(-x/2)
assert f"{chi_three_tail(4):.4f}" == "0.2615"
assert isclose(chi_three_tail(7.81473), .05, abs_tol=1e-7)

# 097--100: normal equations, profiled SSE, and pointwise intervals.
xs, ys = range(5), (1,4,3,6,6)
xbar, ybar = F(sum(xs),5), F(sum(ys),5)
sxx = sum((x-xbar)**2 for x in xs)
sxy = sum((x-xbar)*(y-ybar) for x,y in zip(xs,ys))
slope = sxy/sxx
intercept = ybar-slope*xbar
assert (xbar,ybar,sxx,sxy,intercept,slope) == (2,4,10,12,F(8,5),F(6,5))
residuals = [y-intercept-slope*x for x,y in zip(xs,ys)]
assert sum(residuals) == sum(x*e for x,e in zip(xs,residuals)) == 0
sse = sum(e*e for e in residuals)
assert sse == F(18,5)
for b in (0,1,2):
    a = ybar-b*xbar
    assert sum((y-a-b*x)**2 for x,y in zip(xs,ys)) == sse+sxx*(b-slope)**2
curve_x = range(-2,3)
assert sum(x*(x*x-2) for x in curve_x) == 0
assert [x*x-2 for x in curve_x] == [2,-1,-2,-1,2]
s2 = sse/3
assert s2 == F(6,5)
t3 = 3.182446305284263
assert isclose(t_two_sided(t3,3), .05, abs_tol=1e-10)
band_figure = (ROOT / "figures/100-mean-response-and-prediction-interval.tex").read_text()
band_paths = re.findall(r"plot coordinates \{([^}]+)\}", band_figure)
assert len(band_paths) == 4
for path, (extra, sign) in zip(band_paths, ((1,1),(1,-1),(0,1),(0,-1))):
    pairs = re.findall(r"\(([\d.]+),(-?[\d.]+)\)", path)
    axis = range(41) if sign == 1 else range(40,-1,-1)
    assert [x for x,y in pairs] == [f"{i/10:.1f}" for i in axis]
    for x, y in pairs:
        x = F(x)
        half_width = t3*sqrt(s2*(extra+F(1,5)+(x-xbar)**2/sxx))
        assert f"{intercept+slope*x+sign*half_width:.5f}" == y

print(f"PASS: {EXPECTED_COUNT} TikZ sources, ordered unique references, and probability checks.")
