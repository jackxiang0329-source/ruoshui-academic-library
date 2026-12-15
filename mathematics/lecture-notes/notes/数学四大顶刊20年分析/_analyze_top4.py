# -*- coding: utf-8 -*-
"""
《数学四大顶刊二十年研究概览》配套分析脚本
================================================
功能：
  1) fetch   按 ISSN 抓取四大顶刊近 20 年论文元数据（Crossref API），缓存到 data/
  2) stats   清洗统计，生成 LaTeX 表格与文字分析片段（data/*.tex）
  3) authors 统计高频作者并抓取维基百科简介，生成作者简介章节（data/authors.tex）

四大顶刊：
  Annals of Mathematics     ISSN 0003-486X
  Inventiones Mathematicae  ISSN 0020-9910
  Journal of the AMS        ISSN 0894-0347
  Acta Mathematica          ISSN 0001-5962

用法：
  python _analyze_top4.py fetch            # 抓取并缓存全部数据
  python _analyze_top4.py fetch --limit 5  # 小规模测试（每刊仅 5 条）
  python _analyze_top4.py stats            # 生成统计表格与文字分析
  python _analyze_top4.py authors --top 30 # 生成作者简介（抓取维基）
  python _analyze_top4.py all              # fetch + stats + authors

依赖：仅 Python 标准库（urllib / json / re / datetime / collections）。
输出编码：UTF-8（兼容 XeLaTeX 中文）。
"""

import argparse
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _charts as charts

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
UA = {"User-Agent": "Top4JournalSurvey/1.0 (mailto:1511246666@qq.com)"}

JOURNALS = [
    {"key": "annals",   "name": "数学年刊",         "en": "Annals of Mathematics",
     "issn": "0003-486X"},
    {"key": "inventiones", "name": "数学新进展",     "en": "Inventiones Mathematicae",
     "issn": "0020-9910"},
    {"key": "jams",     "name": "美国数学会杂志",   "en": "Journal of the American Mathematical Society",
     "issn": "0894-0347"},
    {"key": "acta",     "name": "数学学报",         "en": "Acta Mathematica",
     "issn": "0001-5962"},
]

YEAR_FROM = 2006
YEAR_TO = 2026          # 含 2026 当前年度（部分）
DATE_FROM = "2006-01-01"
DATE_TO = "2026-08-31"

# ---------------- 领域关键词词典（按标题/摘要命中数取主领域） ----------------
# 标题命中记 2 分、摘要命中记 1 分；主领域取总分最高者。
FIELDS = {
    "数论": ["number theor", "prime", "elliptic curve", "modular form", "diophantine",
             "congruence", "l-function", "zeta", "riemann", "langlands", "p-adic",
             "sieve", "exponential sum", "arithmetic", "galois representation",
             "abc conjecture", "perfectoid", "anabelian", "additive combinatorics",
             "arithmetic geometr", "number field", "class number", "ideal class",
             "gross-zagier", "birch and swinnerton", "iwasawa", "selmer",
             "heegner", "automorphic form", "automorphic representation",
             "shimura", "tate", "frobenius", "adelic", "theta function",
             "quaternion algebra", "binary quadratic", "pell", "partition number",
             "mordell", "faltings", "parity conjecture", "binary expansion",
             "sum of squares", "waring", "goldbach",              "twin prime", "bounded gaps",
             "polymath", "maynard", "zhang", "zeta function", "dedekind",
             "dirichlet character", "l-functions", "torsion conjecture",
             "mean value theorem", "dirichlet polynomial", "mobius",
             "nilsequence", "transcendence", "algebraic independence",
             "weyl sum", "trace formula", "fundamental lemma", "endoscop",
             "arthur", "siegel", "shidlovskii", "vinogradov", "exponential sum",
             "irrationality", "transcendental", "cyclotomic", "gauss sum",
             "binary forms", "thue equation", "s-unit", "regulator",
             "class field", "reciprocity", "hilbert symbol", "local-global"],
    "代数": ["algebraic", "group", "ring", "module", "lie ", "galois", "cohomolog",
             "homological", "category", "tensor", "field extension", "brauer",
             "noncommutative", "quiver", "algebra", "finite group", "p-group",
             "simple group", "nilpotent", "solvable", "abelian group", "free group",
             "word problem", "group action", "algebraic number", "valuat",
             "local field", "global field", "etale", "profinite", "semisimple",
             "noetherian", "artinian", "local ring", "polynomial ring",
             "free algebra", "hopf algebra", "lie algebra", "group scheme",
             "abstract group", "permutation group", "sporadic", "classification of",
             "bass", "k-theory of", "algebraic k", "homological algebra",
             "derived categor", "triangulated", "model categor", "abelian categor",
             "monoidal", "operad", "enriched", "higher algebra", "infty-categor",
             "∞-categor", "algebraic structure", "witt vector", "picard",
             "formality", "hochschild", "tsygan", "gerstenhaber",
             "deformation quantization", "cycle complex", "periodic homology",
             "cyclic homology", "excision", "assembly map", "farrell-jones",
             "baum-connes", "isomorphism conjecture", "algebraic cycle", "motive"],
    "代数几何": ["variety", "scheme", "sheaf", "birational", "hodge", "etale",
             "motive", "k-theory", "abelian variety", "moduli", "derived categor",
             "stack", "toric", "intersection theor", "algebraic geometry",
             "fano", "calabi-yau", "deligne", "vector bundle", "line bundle",
             "coherent sheaf", "ample", "canonical bundle", "kodaira",
             "enriques", "k3", "rational point", "genus", "curve", "surface",
             "projective", "affine variet", "singularit", "resolution of",
             "minimal model", "mori", "nef", "picard group", "chow",
             "motivic", "tame geometry", "log geometry", "rigid analytic",
             "formal scheme", "algebraic stack", "gerbe", "principal bundle",
             "grassmannian", "flag variety", "hilbert scheme", "jacobian",
             "period map", "mirror symmetry", "derived equivalence", "d-critical"],
    "几何与拓扑": ["manifold", "topolog", "knot", "hyperbolic", "symplectic",
             "riemannian", "ricci", "curvature", "homotopy", "homology",
             "4-manifold", "3-manifold", "foliation", "geometric group",
             "mapping class", "fiber bundle", "characteristic class",
             "gromov", "geodesic", "index theorem", "submanifold", "minimal surface",
             "mean curvature", "yamabe", "einstein", "scalar curvature",
             "sectional curvature", "pinched", "space form", "isometric",
             "symmetric space", "homogeneous space", "quotient singularit",
             "orbifold", "knot invariant", "braid", "link", "torus",
             "surface group", "teichmuller", "moduli space", "mapping class group",
             "geometric structure", "geometrization", "perelman", "poincare",
             "homotopy theor", "stable homotopy", "spectrum", "spectra",
             "cohomology theor", "operad", "stable category", "motivic homotopy",
             "higher algebra", "algebraic topology", "differential topology",
             "surgery", "cobordism", "transversal", "immersed", "embedded surface",
             "genus surface", "handlebody", "hyperbolic geometry", "curvature flow",
             "ricci flow", "mean curvature flow", "geometric analysis",
             "convex geometry", "convex body", "brunn-minkowski", "john ellipsoid",
             "blaschke", "zonoid", "intrinsic geometry", "dimension theory",
             "covering space", "fundamental group", "loop space",
             "lagrangian", "kähler", "kahler", "contact structure",
             "gromov-witten", "symplectic fill", "holonomy", "nearly",
             "sasaki", "moment map", "moment map", "quotient space",
             "geometric invariant", "quaternionic", "projective geometry",
             "incidence", "polar", "spherical geometry", "inversive"],
    "分析与调和分析": ["harmonic", "fourier", "operator algebra", "banach", "hilbert",
             "sobolev", "interpolation", "singular integral", "carleson",
             "littlewood", "function space", "ergodic theor", "von neumann",
             "c*-algebra", "hardy", "complex analysis", "holomorphic",
             "meromorphic", "riemann surface", "conformal", "quasiconformal",
             "univalent", "bloch", "nevanlinna", "value distribution",
             "entire function", "analytic function", "harmonic function",
             "potential theor", "measure theor", "haar measure", "fourier analysis",
             "wavelet", "gabor", "uncertainty principle", "sparse",
             "restriction theor", "kakeya", "maximal function", "bmo",
             "hajlasz", "besov", "triebel", "multilinear", "bilinear",
             "weighted inequality", "muckenhoupt", "square function",
             "randa", "calderon", "zygmund", "singular value", "spectral theor",
             "bounded operator", "compact operator", "toeplitz", "hankel",
             "bergman space", "hardy space", "function algebra", "uniform algebra",
             "polynomial approximation", "approximation theor", "banach space",
             "uniformly convex", "quasi-banach", "frechet", "distribution theor",
             "tempered", "schwartz", "pseudodifferential", "microlocal",
             "extension problem", "whitney", "bounded variation", "bv function",
             "smooth function", "differentiable", "differentiabl", "borel",
             "descriptive", "quasianalytic", "denjoy", "derivativ",
             "implicit function", "morse theory", "lyapunov", "functional equation"],
    "偏微分方程": ["partial differential", "elliptic", "navier-stokes", "schrodinger",
             "wave equation", "heat equation", "regularity", "viscosity",
             "free boundary", "minimal surface", "prescribed curvature",
             "pdes", "einstein equation", "hyperbolic equation", "conservation law",
             "dispersive", "nonlinear pde", "weak solution", "entropy solution",
             "blow-up", "blowup", "solvability", "dirichlet problem",
             "neumann problem", "obstacle problem", "monge-ampere", "p-laplacian",
             "laplacian", "bi-harmonic", "biharmonic", "stokes equation",
             "euler equation", "incompressible", "vortex", "differential equation",
             "differential inequalit", "evolution equation", "parabolic",
             "elliptic equation", "variational problem", "euler-lagrange",
             "isoperimetric", "optimal transport", "transport equation",
             "monge-kantorovich", "ricci flow equation", "keller-segel",
             "reaction-diffusion", "semilinear", "quasilinear", "fully nonlinear",
             "viscosity solution", "gradient flow", "critical point",
             "variational method", "concentration", "desingularization of",
             "water wave", "muskat", "onsager", "inverse problem", "conductivity",
             "fluid", "turbulence", "shock", "rarefaction", "boundary layer",
             "elasticity", "acoustic", "interface", "stefan problem",
             "free boundary", "obstacle", "min-max theory", "minimax",
             "geometric measure", "integral geometry", "isoperimetric",
             "faber-krahn", "spectral problem", "eigenvalue", "hot spot",
             "calderon", "tomography", "scattering theory"],
    "概率论": ["random", "stochastic", "brownian", "martingale", "gaussian",
             "markov", "probability", "percolation", "random walk",
             "branching", "large deviation", "central limit", "random matrix",
             "wigner", "eigenvalue statistics", "gaussian process", "random graph",
             "random field", "conditional", "expectation", "measure-valued",
             "interacting particle", "spin glass", "random environment",
             "mixing time", "coupling", "concentration inequality",
             "tail bound", "law of large", "stable process", "levy process",
             "queuing", "renewal", "extremal process", "point process",
             "random measure", "stochastic calculus", "ito", "semimartingale",
             "stochastic differential", "optimal stopping", "probabilistic method",
             "random permutation", "random polynomial", "determinantal point",
             "random cluster", "potts model", "ising model", "self-avoiding",
             "lattice animal", "random surfaces", "wasserstein", "brownian motion",
             "randomized algorithm", "monte carlo", "quenched"],
    "动力系统": ["dynamical", "orbit", "chaotic", "iteration", "entropy",
             "expanding map", "billiard", "tent map", "unimodal", "rotation",
             "ergodic theor", "measurable dynamics", "topological dynamics",
             "symbolic dynamics", "shift of finite", "subshift", "julia set",
             "mandelbrot", "iteration of", "critical orbit", "renormalization",
             "feigenbaum", "saddle-node", "hyperbolic dynamics", "anosov",
             "geodesic flow", "horocyclic", "interval exchange", "rotation number",
             "irrational rotation", "diophantine dynamics", "fast-slow",
             "slow manifold", "attractor", "strange attractor", "lyapunov exponent",
             "spectral theory of", "schrodinger operator", "almost periodic",
             "quasiperiodic", "birkhoff", "poincare recurrence", "mixing of",
             "conley", "conley index", "lagrangian system", "hamiltonian dynamics",
             "periodic orbit", "homoclinic", "heteroclinic", "bifurcation",
             "invariant measure", "invariant set", "dimension of",
             "fractal dimension", "hausdorff dimension", "box dimension"],
    "组合学": ["graph", "combinatorial", "ramsey", "matroid", "hypergraph",
             "partition", "extremal", "coloring", "matching", "combinatorics",
             "subsequence", "permutation pattern", "combinatorial design",
             "latin square", "block design", "code theory", "coding theor",
             "error-correcting", "extremal combinatorics", "graph theory",
             "tree", "forest", "vertex", "edge", "independent set",
             "clique", "chromatic", "graphon", "szemeredi", "van der waerden",
             "arithmetic progression", "sum-free", "cap set", "polynomial method",
             "cayley graph", "expander", "spectral gap", "random graph",
             "planar graph", "minor", "graph minor", "tournament", "poset",
             "lattice of", "intersecting family", "erdos", "sperner",
             "turan", "hypercube", "word combinatorics", "scattered",
             "embeddability", "universal sequence", "discrepancy"],
    "数学物理": ["quantum", "gauge", "string", "field theory", "integrable",
             "conformal", "statistical mechanics", "soliton", "lattice model",
             "topological quantum", "vertex operator", "anyon", "quantum field",
             "quantum group", "conformal field", "renormalization group",
             "critical phenomena", "phase transition", "transfer matrix",
             "hubbard", "heisenberg model", "spin chain", "q-operator",
             "bethe ansatz", "yang-baxter", "integrable system", "lax pair",
             "hamiltonian", "classical mechanics", "celestial mechanics",
             "n-body", "three-body", "general relativit", "einstein field",
             "black hole", "quantum gravity", "loop quantum", "matrix model",
             "topological field", "tqft", "frobenius manifold", "quantum cohomolog",
             "mirror symmetry", "holomorphic anomaly", "superconformal",
             "supersymmetr", "superstring", "ads/cft", "schwinger", "fefferman",
             "spectral zeta", "functional integral", "path integral",
             "anderson", "localization", "mott", "conductivity",
             "mobility edge", "spectral measure", "idempotent",
             "schrodinger operator", "quantum walk", "quantum information",
             "entanglement", "qubit", "topological insulator", "anyon"],
    "表示论": ["representation", "character", "yangian", "quantum group", "hecke",
             "wigner", "irreducible", "induced representation", "crystal",
             "plethysm", "symmetric function", "representation theor",
             "irreducible representation", "highest weight", "verma",
             "kazhdan-lusztig", "soergel", "affine lie", "kac-moody",
             "root system", "weyl group", "coxeter", "artin group",
             "braid group", "young diagram", "schur", "symmetric group",
             "general linear group", "classical group", "spherical function",
             "gelfand", "harish-chandra", "unitary representation",
             "square-integrable representation", "parabolic induction",
             "local langlands", "arthur", "langlands program", "functoriality",
             "endoscopy", "local-global", "gross-prasad", "theta correspondence",
             "dual pair", "rational representation", "tensor category",
             "modular representation", "block theory", "defect group"],
    "逻辑与集合论": ["logic", "set theor", "model theor", "proof theor", "recursion",
             "computability", "forcing", "cardinal", "descriptive set",
             "axiom of choice", "continuum hypothesis", "determinacy",
             "large cardinal", "inner model", "woodin", "foundation of",
             "reverse mathematics", "second-order arithmetic", "independence of"],
    "计算数学与算法": ["algorithm", "computational", "complexity", "polynomial time",
             "np-", "approximation", "randomized algorithm", "quantum algorithm",
             "computational geometry", "complexity theor", "complexity class",
             "p vs np", "exponential time", "parameterized", "fixed-parameter",
             "approximation algorithm", "streaming", "online algorithm",
             "property testing", "computational problem", "np-hard", "np-complete",
             "algorithmic", "fast algorithm", "sublinear", "matrix multiplication",
             "fast fourier", "numerical", "rounding", "semidefinite programming",
             "linear programming", "integer programming", "optimization"],
}

FIELDS_ORDER = ["数论", "代数", "代数几何", "几何与拓扑", "分析与调和分析",
                "偏微分方程", "概率论", "动力系统", "组合学", "数学物理",
                "表示论", "逻辑与集合论", "计算数学与算法", "其他"]

# 卷首/编辑性记录黑名单（非研究论文，剔除）
TITLE_BLACKLIST = ["front matter", "back matter", "table of contents",
                   "editorial", "preface", "introduction to the",
                   "issue information", "announcement", "correction to",
                   "erratum", "addendum", "obituary"]


# ---------------- 工具函数 ----------------
def esc(s):
    """LaTeX 转义（表格单元格用）。"""
    if s is None:
        return ""
    s = str(s)
    return (s.replace("\\", "\\textbackslash{}").replace("{", "\\{").replace("}", "\\}")
             .replace("&", "\\&").replace("%", "\\%").replace("#", "\\#")
             .replace("_", "\\_").replace("$", "\\$").replace("~", "\\textasciitilde{}")
             .replace("^", "\\textasciicircum{}"))


# 常见 LaTeX 数学符号 -> Unicode（用于清洗标题中的内联数学）
MATH_SYMBOLS = {
    r"\mathbb{R}": "ℝ", r"\mathbb{C}": "ℂ", r"\mathbb{N}": "ℕ",
    r"\mathbb{Z}": "ℤ", r"\mathbb{Q}": "ℚ", r"\mathbb{F}": "𝔽",
    r"\mathbb{P}": "ℙ", r"\mathbb{H}": "ℍ", r"\mathbb{T}": "𝕋",
    r"\mathbb{A}": "𝔸", r"\mathbb{S}": "𝕊",
    r"\infty": "∞", r"\in": "∈", r"\geq": "≥", r"\leq": "≤",
    r"\ne": "≠", r"\alpha": "α", r"\beta": "β", r"\gamma": "γ",
    r"\delta": "δ", r"\epsilon": "ε", r"\theta": "θ", r"\lambda": "λ",
    r"\mu": "μ", r"\pi": "π", r"\sigma": "σ", r"\tau": "τ",
    r"\varphi": "φ", r"\times": "×", r"\cdot": "·", r"\sqrt": "√",
}


def simplify_math(s):
    """将标题中的 LaTeX 内联数学转成近似 Unicode 文本。"""
    for k, v in MATH_SYMBOLS.items():
        s = s.replace(k, v)
    s = re.sub(r"\\[a-zA-Z]+\*?", "", s)
    s = re.sub(r"[{}^_]", "", s)
    return s.strip()


# Letterlike 符号与常见符号 -> ASCII（TeXGyre 无这些字形）
LETTERLIKE = {"ℂ": "C", "ℍ": "H", "ℕ": "N", "ℙ": "P", "ℚ": "Q", "ℝ": "R",
              "ℤ": "Z", "ℌ": "H", "ℑ": "I", "ℜ": "R", "ℓ": "l",
              "℧": "", "℘": "P", "ℵ": "aleph", "ℶ": "beth",
              "∅": "", "∈": "in", "∑": "sum", "∏": "prod", "∞": "inf",
              "ℎ": "h", "ℳ": "M", "ℊ": "g", "′": "'"}


def math_ascii(s):
    """将 Unicode 数学字母数字与 Letterlike 符号转为基础拉丁字符，避免缺字。"""
    out = []
    for ch in s:
        o = ord(ch)
        if 0x1D400 <= o <= 0x1D7FF:
            if 0x1D434 <= o <= 0x1D44D:      # 数学斜体大写 A-Z
                out.append(chr(o - 0x1D434 + 65))
            elif 0x1D44E <= o <= 0x1D467:    # 数学斜体小写 a-z
                out.append(chr(o - 0x1D44E + 97))
            elif 0x1D538 <= o <= 0x1D551:    # 数学双线大写 A-Z
                out.append(chr(o - 0x1D538 + 65))
            elif 0x1D552 <= o <= 0x1D56B:    # 数学双线小写 a-z
                out.append(chr(o - 0x1D552 + 97))
            elif 0x1D6FC <= o <= 0x1D71B:    # 数学斜体希腊小写（alpha..）
                GREEK_SM = "αβγδεζηθικλμνξοπρστυφχψω"
                out.append(GREEK_SM[o - 0x1D6FC] if o - 0x1D6FC < len(GREEK_SM) else "")
            else:
                out.append("")
        elif ch in LETTERLIKE:
            out.append(LETTERLIKE[ch])
        elif 0x0370 <= o <= 0x03FF:          # 希腊文（TeXGyre 部分缺失）-> 删除
            out.append("")
        else:
            out.append(ch)
    return "".join(out)


def clean_author(s):
    """作者名清洗：仅保留 ASCII 与常见重音拉丁字符。"""
    out = []
    for ch in s or "":
        o = ord(ch)
        if ch.isascii() or (0x00C0 <= o <= 0x024F):
            out.append(ch)
        elif ch.isspace():
            out.append(" ")
        else:
            out.append("")
    return re.sub(r"\s+", " ", "".join(out)).strip()


def clean_title(t, maxlen=0):
    """清洗期刊标题：去 HTML 标签、LaTeX 数学转 ASCII、命令剥离；可选截断并加省略号。"""
    t = t or ""
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    t = re.sub(r"\$([^$]*)\$", lambda m: simplify_math(m.group(1)), t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    t = re.sub(r"[{}^_]", "", t)
    t = math_ascii(t)
    t = re.sub(r"\s+", " ", t).strip()
    if maxlen and len(t) > maxlen:
        t = t[:maxlen].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
    return t


def clean_bio(s, maxlen=0):
    """清洗维基简介：去 IPA 音标方括号、去非拉丁（除中文与常见重音）字符，控制长度。"""
    s = s or ""
    s = re.sub(r"\[[^\]]*\]", "", s)          # 去 IPA [aʁˈtuʁ...]
    s = re.sub(r"\([^()]*IPA[^()]*\)", "", s)
    out = []
    for ch in s:
        o = ord(ch)
        if ch.isascii():
            out.append(ch)
        elif 0x4E00 <= o <= 0x9FFF or 0x3000 <= o <= 0x303F:  # 保留中文
            out.append(ch)
        elif 0x00C0 <= o <= 0x024F:                            # Latin-1 扩展（é 等）
            out.append(ch)
        elif ch.isspace():
            out.append(ch)
        else:
            out.append("")                                     # 其余（西里尔/希腊/IPA等）删除
    s = "".join(out)
    s = re.sub(r"\s+", " ", s).strip()
    if maxlen and len(s) > maxlen:
        s = s[:maxlen].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
    return s


def classify(title, abstract=""):
    """按标题+摘要关键词判定领域，返回 (主领域, 命中领域列表)。"""
    t = (title or "").lower()
    a = (abstract or "").lower()[:500]
    hits = []
    for field, kws in FIELDS.items():
        n = sum(2 if k in t else (1 if k in a else 0) for k in kws)
        if n > 0:
            hits.append((field, n))
    if not hits:
        return "其他", []
    hits.sort(key=lambda x: -x[1])
    return hits[0][0], hits


def http_get(url, timeout=30, retries=3):
    """带重试的 GET，返回解码后的文本；失败返回 None。"""
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except Exception as e:
            if i == retries - 1:
                try:
                    print("  [warn] GET failed:", url[:120], "|", e)
                except UnicodeEncodeError:
                    print("  [warn] GET failed:", url[:120].encode("ascii", "replace").decode("ascii"))
                return None
            time.sleep(1.5 * (i + 1))
    return None


# ---------------- 1. 抓取 ----------------
def fetch(limit=None):
    os.makedirs(DATA_DIR, exist_ok=True)
    total_all = 0
    for j in JOURNALS:
        issn = j["issn"]
        raw_path = os.path.join(DATA_DIR, "raw_%s.json" % issn.replace("-", ""))
        items = []
        cursor = "*"
        page = 0
        while True:
            params = {
                "filter": "from-pub-date:%s,until-pub-date:%s" % (DATE_FROM, DATE_TO),
                "rows": "200",
                "cursor": cursor,
                "select": "DOI,title,author,issued,volume,issue,page,container-title,"
                          "is-referenced-by-count,abstract,URL",
            }
            url = ("https://api.crossref.org/journals/%s/works?%s"
                   % (issn, urllib.parse.urlencode(params)))
            txt = http_get(url)
            if txt is None:
                print("[%s] 抓取失败（网络/接口），已缓存 %d 条" % (j["key"], len(items)))
                break
            data = json.loads(txt)
            items_this = data.get("message", {}).get("items", [])
            items.extend(items_this)
            page += 1
            print("[%s] page %d: 累计 %d 条" % (j["key"], page, len(items)))
            if limit and len(items) >= limit:
                items = items[:limit]
                break
            cursor = data.get("message", {}).get("next-cursor")
            if not cursor or not items_this:
                break
            time.sleep(0.4)  # 尊重 API 限速
        with io.open(raw_path, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=1)
        total_all += len(items)
        print("[%s] 完成，共 %d 条 -> %s" % (j["key"], len(items), raw_path))
    print("全部期刊合计 %d 条" % total_all)


# ---------------- 2. 清洗与统计 ----------------
def load_all():
    records = {}   # doi -> record
    for j in JOURNALS:
        raw_path = os.path.join(DATA_DIR, "raw_%s.json" % j["issn"].replace("-", ""))
        if not os.path.isfile(raw_path):
            print("[warn] 缺少缓存 %s，请先运行 fetch" % raw_path)
            continue
        with io.open(raw_path, encoding="utf-8") as f:
            items = json.load(f)
        for it in items:
            doi = it.get("DOI")
            if not doi or doi in records:
                continue
            title = (it.get("title") or [""])[0]
            if not title.strip():
                continue
            if title.lower().strip() in TITLE_BLACKLIST:
                continue
            # 出版年份（issued 优先）
            year = None
            for key in ("issued", "published-print", "published-online", "created"):
                dp = it.get(key, {}).get("date-parts")
                if dp and dp[0]:
                    year = dp[0][0]
                    break
            if year is None or not (YEAR_FROM <= year <= YEAR_TO):
                continue
            authors = []
            for a in it.get("author", []) or []:
                fam = a.get("family", "")
                giv = a.get("given", "")
                orcid = a.get("ORCID", "").replace("http://orcid.org/", "")
                name = (giv + " " + fam).strip() if (giv or fam) else "佚名"
                authors.append({"name": name, "orcid": orcid})
            records[doi] = {
                "doi": doi, "title": title, "year": year,
                "journal": j["key"],
                "authors": authors,
                "volume": it.get("volume", ""), "issue": it.get("issue", ""),
                "page": it.get("page", ""),
                "cites": it.get("is-referenced-by-count", 0) or 0,
                "abstract": re.sub(r"<[^>]+>", " ", it.get("abstract", "") or "").strip(),
            }
    return records


def author_norm(a):
    """作者名规范化：转小写、去标点，用于统计同一作者。"""
    return re.sub(r"[^a-z ]", "", a["name"].lower()).strip()


def build_stats():
    records = load_all()
    if not records:
        print("[error] 无数据，请先 python _analyze_top4.py fetch")
        return
    print("共加载 %d 篇论文" % len(records))

    # --- 年度 × 期刊 ---
    years = sorted(set(r["year"] for r in records.values()))
    yearly = defaultdict(lambda: defaultdict(int))
    for r in records.values():
        yearly[r["year"]][r["journal"]] += 1

    # --- 领域统计 ---
    field_j = defaultdict(lambda: defaultdict(int))
    field_year = defaultdict(lambda: defaultdict(int))
    for r in records.values():
        f, _ = classify(r["title"], r["abstract"])
        r["field"] = f
        field_j[f][r["journal"]] += 1
        field_year[f][r["year"]] += 1

    # --- 作者统计 ---
    author_count = Counter()
    author_meta = defaultdict(list)
    for r in records.values():
        for a in r["authors"]:
            n = author_norm(a)
            author_count[n] += 1
            author_meta[n].append((a["name"], r["doi"]))

    # --- 各刊统计 ---
    journal_total = Counter(r["journal"] for r in records.values())

    dump_stats(records, years, yearly, field_j, field_year, author_count,
               author_meta, journal_total)


def dump_stats(records, years, yearly, field_j, field_year, author_count,
               author_meta, journal_total):
    os.makedirs(DATA_DIR, exist_ok=True)
    total = len(records)
    jmap = {j["key"]: j for j in JOURNALS}

    # 1) intro_stats.tex：总体概览
    n_authors = len(author_count)
    avg_year = sum(r["year"] for r in records.values()) / total
    cites_top = sorted(records.values(), key=lambda r: -r["cites"])[:5]
    lines = [
        "\\section*{总体概览}",
        "\\begin{itemize}",
        "  \\item 数据窗：%d 年 1 月至 %d 年 8 月，共收录论文 \\textbf{%d} 篇（去重后）。"
        % (YEAR_FROM, YEAR_TO, total),
        "  \\item 涉及作者（去重后）约 \\textbf{%d} 位；平均每年约 %.1f 篇；作者人均发文 %.2f 篇。"
        % (n_authors, total / max(1, len(years)), total / max(1, n_authors)),
        "  \\item 各刊篇数：" + "；".join(
            "%s \\textbf{%d}" % (jmap[k]["name"], journal_total[k]) for k in jmap),
        "\\end{itemize}",
        "\\subsection*{高被引论文（Crossref 引用数前 5）}",
        "\\begin{enumerate}",
    ]
    for i, r in enumerate(cites_top, 1):
        au = "、".join(a["name"] for a in r["authors"][:3])
        lines.append(
            "  \\item \\textbf{%s}（%s，%d 年，被引 %d 次）\\\\%s"
            % (esc(clean_title(r["title"], 110)), jmap[r["journal"]]["name"],
               r["year"], r["cites"], esc(au)))
    lines.append("\\end{enumerate}")
    write_tex("intro_stats.tex", lines)

    # 2) yearly_table.tex：年度发文量表
    lines = [
        "\\section{逐年发文量}",
        "\\begin{datalongtable}{l" + "r" * (len(jmap) + 1) + "}",
        "\\toprule",
        "年份 & " + " & ".join(jmap[k]["name"] for k in jmap) + " & 合计 \\\\",
        "\\midrule",
    ]
    for y in years:
        row = [str(y)]
        s = 0
        for k in jmap:
            row.append(str(yearly[y][k]))
            s += yearly[y][k]
        row.append(str(s))
        lines.append("  " + " & ".join(row) + " \\\\")
    lines += ["\\bottomrule", "\\end{datalongtable}"]
    write_tex("yearly_table.tex", lines)

    # 3) yearly_analysis.tex：文字分析
    first, last = years[0], years[-1]
    first_tot = sum(yearly[first].values())
    last_tot = sum(yearly[last].values())
    growth = (last_tot - first_tot) / max(1, first_tot) * 100
    peak_y = max(years, key=lambda y: sum(yearly[y].values()))
    peak_v = sum(yearly[peak_y].values())
    lines = [
        "\\section{文字分析}",
        "从 %d 年的 %d 篇到 %d 年（截至 8 月）的 %d 篇，二十年间四刊年发文总量总体%s；"
        "峰值出现在 %d 年（%d 篇）。需要说明的是：各刊近年多有\"在线优先\"（online-first）发布，"
        "Crossref 的出版日期口径与纸质出刊存在错位，且 2026 年数据仅统计至 8 月，故末年数值偏低属正常现象。"
        % (first, first_tot, last, last_tot,
           "呈上升趋势" if growth >= 0 else "略有回落", peak_y, peak_v),
        "\\begin{itemize}",
    ]
    for k in jmap:
        seq = [yearly[y][k] for y in years]
        avg = sum(seq) / len(seq)
        mx = max(years, key=lambda y: yearly[y][k])
        lines.append(
            "  \\item \\textbf{%s}：二十年共 %d 篇，年均 %.1f 篇，峰值 %d 年（%d 篇）。"
            % (jmap[k]["name"], journal_total[k], avg, mx, yearly[mx][k]))
    lines += [
        "\\end{itemize}",
        "四刊篇幅与录稿政策各不相同：数学年刊与数学学报坚持\"少而精\"，年发文量长期保持在数十篇量级；",
        "数学新进展与 JAMS 近年发文量相对更大。总体而言，四刊合计年发文量约在 %d--%d 篇之间。"
        % (min(sum(yearly[y].values()) for y in years),
           max(sum(yearly[y].values()) for y in years)),
    ]
    write_tex("yearly_analysis.tex", lines)

    # 4) field_table.tex：领域分布表
    lines = [
        "\\section{领域分布总表}",
        "\\begin{datalongtable}{lr" + "r" * len(jmap) + "r}",
        "\\toprule",
        "领域 & 篇数 & " + " & ".join(jmap[k]["name"] for k in jmap) + " & 占比 \\\\",
        "\\midrule",
    ]
    for f in FIELDS_ORDER:
        fj = field_j.get(f, {})
        s = sum(fj.values())
        if s == 0:
            continue
        row = [f, str(s)]
        for k in jmap:
            row.append(str(fj.get(k, 0)))
        row.append("%.1f\\%%" % (s / total * 100))
        lines.append("  " + " & ".join(row) + " \\\\")
    lines += ["\\bottomrule", "\\end{datalongtable}"]
    write_tex("field_table.tex", lines)

    # 5) field_analysis.tex：领域趋势文字（前几年 vs 后几年）
    mid = (years[0] + years[-1]) // 2
    lines = [
        "\\section{领域格局与演变}",
        "以下比较前半程（%d--%d 年）与后半程（%d--%d 年）的领域占比变化。"
        % (years[0], mid, mid + 1, years[-1]),
        "\\begin{itemize}",
    ]
    for f in FIELDS_ORDER:
        fy = field_year.get(f, {})
        pre = sum(v for y, v in fy.items() if y <= mid)
        post = sum(v for y, v in fy.items() if y > mid)
        if pre + post == 0:
            continue
        ratio = post / max(1, pre)
        trend = "显著增长" if ratio > 1.5 else ("明显回落" if ratio < 0.7 else "基本稳定")
        lines.append(
            "  \\item \\textbf{%s}：前半程 %d 篇、后半程 %d 篇（比值 %.2f），趋势：%s。"
            % (f, pre, post, ratio, trend))
    lines += [
        "\\end{itemize}",
        "注：领域判定依据标题关键词自动匹配，\\emph{其他}类为未能归类者；",
        "同一论文可能命中多领域，此处按主领域（命中关键词最多者）计入一次。",
    ]
    write_tex("field_analysis.tex", lines)

    # 6) journal_stats.tex：各刊概况统计
    lines = [
        "\\section{各刊二十年统计}",
        "\\begin{datalongtable}{lrrrr}",
        "\\toprule",
        "期刊 & 总篇数 & 年均 & 作者数 & 篇均被引 \\\\",
        "\\midrule",
    ]
    for k in jmap:
        rs = [r for r in records.values() if r["journal"] == k]
        auts = set()
        for r in rs:
            for a in r["authors"]:
                auts.add(author_norm(a))
        avg_c = sum(r["cites"] for r in rs) / max(1, len(rs))
        lines.append("  %s & %d & %.1f & %d & %.1f \\\\"
                     % (jmap[k]["name"], len(rs), len(rs) / max(1, len(years)),
                        len(auts), avg_c))
    lines += ["\\bottomrule", "\\end{datalongtable}"]
    write_tex("journal_stats.tex", lines)

    # 7) papers_by_field.tex：按领域的代表性论文（压缩版：每领域 5 篇、小字号、简介截断）
    lines = ["\\section{代表性论文选介}",
             "以下各领域按 Crossref 引用数选出篇数最多者（每领域至多 5 篇），",
             "并附论文标题、作者、出处与内容简介（简介取自 Crossref 收录摘要，如无摘要则仅给出标题）。"]
    for f in FIELDS_ORDER:
        rs = [r for r in records.values() if r.get("field") == f]
        if not rs:
            continue
        rs.sort(key=lambda r: -r["cites"])
        lines.append("\\subsection{%s（%d 篇）}" % (f, len(rs)))
        lines.append("\\begin{footnotesize}")
        lines.append("\\setlength{\\tabcolsep}{6pt}")
        lines.append("\\begin{datalongtable}{p{7.2cm}p{3.9cm}p{2.9cm}cc}")
        lines.append("\\toprule 标题 & 作者 & 出处 & 年份 & 被引 \\\\ \\midrule")
        notes = []
        for i, r in enumerate(rs[:5], 1):
            names = [clean_author(a["name"]) for a in r["authors"][:3]]
            au = "、".join(names)
            if len(r["authors"]) > 3:
                au += " 等"
            if len(au) > 18:
                au = names[0] + " 等"
            src = jmap[r["journal"]]["name"]
            title = clean_title(r["title"], 38)
            lines.append("  %s & %s & %s & %d & %d \\\\"
                         % (esc(title), esc(au), esc(src), r["year"], r["cites"]))
            lines.append("  \\midrule")
            all_au = "、".join(clean_author(a["name"]) for a in r["authors"])
            notes.append("%d)\\ %s（%s，%s）" % (i, clean_title(r["title"], 130), all_au, r["year"]))
        lines.append("\\bottomrule \\end{datalongtable}")
        lines.append("\\end{footnotesize}")
        if notes:
            lines.append("\\par\\medskip")
            lines.append("\\begin{footnotesize}\\noindent\\textbf{完整信息：}\\\\")
            for note in notes:
                lines.append("%s\\\\" % note)
            lines.append("\\end{footnotesize}")
    write_tex("papers_by_field.tex", lines)

    # 8) yearly_line.tex：四大刊逐年发文量折线图（纯 tikz）
    series = {}
    for i, k in enumerate(jmap):
        series[jmap[k]["name"]] = [(y, yearly[y][k]) for y in years]
    charts.line_chart(series, "yearly_line.tex", "发文量（篇）",
                      "四大顶刊逐年发文量（%d--%d）" % (years[0], years[-1]),
                      ["blue", "red", "green!55!black", "orange"])

    # 9) field_bar.tex：领域分布横向条形图（标签横排，避免重叠）
    items = [(f, sum(field_j[f].values())) for f in FIELDS_ORDER
             if sum(field_j[f].values()) > 0]
    items.sort(key=lambda x: -x[1])
    charts.hbar_chart(items, "field_bar.tex", "篇数",
                      "四大顶刊论文研究领域分布（近二十年）",
                      color="teal!70", bar_h=0.62)

    print("[ok] stats 完成，已生成 data/ 下各 .tex 片段")


def write_tex(name, lines):
    path = os.path.join(DATA_DIR, name)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("[ok] ->", os.path.relpath(path, BASE_DIR))


# ---------------- 3. 作者简介 ----------------
_WIKI_CACHE = None


def _wiki_cache_load():
    global _WIKI_CACHE
    if _WIKI_CACHE is None:
        p = os.path.join(DATA_DIR, "wiki_cache.json")
        try:
            with io.open(p, encoding="utf-8") as f:
                _WIKI_CACHE = json.load(f)
        except Exception:
            _WIKI_CACHE = {}
    return _WIKI_CACHE


def _wiki_cache_save():
    p = os.path.join(DATA_DIR, "wiki_cache.json")
    try:
        with io.open(p, "w", encoding="utf-8") as f:
            json.dump(_WIKI_CACHE, f, ensure_ascii=False)
    except Exception:
        pass


# 在线抓取开关：默认离线（仅用缓存），--online 时在线抓取
ONLINE = False


def wiki_summary(name, lang="en"):
    """抓取维基百科页面摘要（intro），带成功缓存；失败返回 None（不缓存）。"""
    cache = _wiki_cache_load()
    key = "%s:%s" % (lang, name)
    if key in cache:
        t0, e0 = cache[key]
        return t0, (e0 or None)
    if not ONLINE:
        return None, None
    api = "https://%s.wikipedia.org/w/api.php" % lang
    params = urllib.parse.urlencode({
        "action": "query", "list": "search", "srsearch": name + " mathematician",
        "srlimit": "1", "format": "json",
    })
    txt = http_get(api + "?" + params)
    if not txt:
        return None, None
    data = json.loads(txt)
    hits = data.get("query", {}).get("search", [])
    if not hits:
        return None, None
    # 人名校验：词条标题应包含作者名与姓（避免 Chao Li -> Buwei Yang Chao 误匹配）
    words = [w for w in name.split() if len(w) > 1]
    title = None
    for h in hits:
        tl = h["title"].lower()
        if all(w.lower() in tl for w in words):
            title = h["title"]
            break
    if not title:
        return None, None
    params2 = urllib.parse.urlencode({
        "action": "query", "prop": "extracts", "exintro": "1", "explaintext": "1",
        "titles": title, "format": "json",
    })
    txt2 = http_get(api + "?" + params2)
    if not txt2:
        return title, None
    pages = json.loads(txt2).get("query", {}).get("pages", {})
    for _, p in pages.items():
        ext = p.get("extract")
        if ext:
            cache[key] = [title, ext[:800]]
            _wiki_cache_save()
            return title, ext[:800]
    return title, None


def oa_author_affiliation(name, mailto="1511246666@qq.com"):
    """用 OpenAlex authors API 获取作者的任职机构（last_known_institutions）。"""
    if not ONLINE:
        return None
    url = "https://api.openalex.org/authors?" + urllib.parse.urlencode(
        {"search": name, "per-page": "1", "mailto": mailto})
    txt = http_get(url)
    if not txt:
        return None
    try:
        d = json.loads(txt)
        r = (d.get("results") or [{}])[0]
        inst = r.get("last_known_institutions") or []
        for it in inst:
            nm = it.get("display_name")
            if nm:
                return nm
    except Exception:
        pass
    return None


# 人工注记：修正/补充关键作者的履历与趣闻（OpenAlex 同名匹配或维基简介不足时）
AUTHOR_NOTES = {
    "Chenyang Xu": "许晨阳，1981 年生于中国重庆；北京大学理学学士（2001）与硕士（2004），美国普林斯顿大学博士（2007，导师 János Kollár）；"
                    "曾执教北京大学（2007--2018）、美国麻省理工学院（2018--2021），2021 年起任普林斯顿大学教授；"
                    "研究领域为双有理几何、极小模型纲领与 K-稳定性；2017 年与他人共同获颁新视野数学奖（New Horizons in Mathematics Prize），2018 年当选美国数学会会士。",
    "Larry Guth": "王虹（Hong Wang）的博士导师：王虹 2020 年在麻省理工学院获博士学位（导师即 Guth），"
                  "2025 年与他人合作证明三维 Kakeya 猜想，并因此荣获 2026 年菲尔兹奖。",
    "József Balogh": "匈牙利裔组合学家，任教于伊利诺伊大学厄巴纳-香槟分校（UIUC），研究极值组合、图论与随机图。",
    "Vitali Kapovitch": "美国密歇根大学（现多伦多大学）教授，研究黎曼几何与度量几何。",
    "Jaume Gomis": "加拿大理论物理学家，任教于加拿大理论物理周边研究所（Perimeter Institute），研究弦论与量子场论。",
    "Chao Li": "李超，北京大学数学学士（本科导师胡俊峰），美国斯坦福大学博士（导师 Rick Schoen 与 Brian White）；"
                "曾任普林斯顿大学讲师，现任纽约大学库朗数学科学研究所副教授；研究方向为微分几何、偏微分方程与几何测度论，"
                "近期关注极小曲面、数量曲率与数学广义相对论；获斯隆研究奖学金（Sloan Research Fellowship）。"
                "主页：\\url{https://math.nyu.edu/~cl2765/}",
}


# 人工任职修正：OpenAlex 同名误匹配或字段异常时使用
AUTHOR_AFF_FIX = {
    "Simon Brendle": "哥伦比亚大学（Columbia University）",
    "Roman Bezrukavnikov": "麻省理工学院（MIT）",
    "Song Sun": "加州大学伯克利分校（UC Berkeley）",
    "Frank Merle": "法国凡尔赛大学（UVSQ）与高等科学研究所（IHES）",
    "Chao Li": "纽约大学库朗数学科学研究所（Courant Institute, NYU）副教授",
}


# 常见中国姓氏（用于识别华人作者）
CHINESE_SURNAMES = {
    "Li", "Wang", "Zhang", "Liu", "Chen", "Yang", "Huang", "Zhao", "Wu", "Zhou",
    "Xu", "Sun", "Ma", "Zhu", "Hu", "Guo", "Lin", "He", "Gao", "Luo", "Zheng",
    "Liang", "Xie", "Song", "Tang", "Han", "Feng", "Deng", "Cao", "Peng", "Zeng",
    "Xiao", "Cai", "Pan", "Yuan", "Dong", "Tan", "Hong", "Ji", "Jiang", "Shen",
    "Lu", "Yao", "Du", "Qi", "Fu", "Dai", "Ruan", "Qiu", "Wei", "Cheng", "Tu",
    "Fan", "Yu", "Fang", "Liao", "Meng", "Nie", "Ren", "Shao", "Shi", "Su",
    "Wan", "Wen", "Xia", "Xiang", "Xin", "Xing", "Yan", "Yin", "You", "Zhan",
    "Zhao", "Zhong", "Zhuang", "Cui", "Ding", "Duan", "Ge", "Gong", "Gu", "Hao",
    "Hou", "Jia", "Jin", "Kang", "Ke", "Kong", "Kuang", "Lai", "Lei", "Lou",
    "Lv", "Mei", "Miao", "Min", "Mo", "Niu", "Ouyang", "Pei", "Qin", "Rao",
    "Rong", "Shang", "Shu", "Si", "Sui", "Teng", "Tian", "Tong", "Weng", "Xue",
    "Ye", "Yi", "Ying", "Yue", "Zhai", "Zhi", "Zhuo", "Zong", "Bao", "Chang",
    "Chao", "Chi", "Chu", "Cong", "Di", "Dou", "Fei", "Gan", "Geng", "Gou",
    "Guan", "Gui", "Hua", "Huo", "Jiao", "Jing", "Ju", "Kou", "Lan", "Long",
    "Mao", "Mu", "Nian", "Ou", "Pang", "Pu", "Qian", "Qiao", "Qing", "Qu",
    "Ran", "Rui", "Sang", "Shou", "Tao", "Tie", "Xiong", "Zang", "Zou",
}


# 明确非中文的韩/日/越姓氏（中文同形异拼的不含，如 Kang/Han/Hong/Hwang/Lee）
KOREAN_ETC_FAMILIES = {
    "Kim", "Park", "Choi", "Jung", "Yoon", "Ahn", "Shin", "Moon", "Kwak", "Ryu",
    "Suh", "Bae", "Cho", "Heo", "Jang", "Jeon", "Jeong", "Joo", "Ko", "Kwon",
    "Lim", "Na", "Oh", "Paik", "Sohn", "Sung", "Yoo", "Yun", "Goh", "Woo",
    "Nguyen", "Tran", "Pham", "Hoang", "Vu", "Phan", "Dang", "Bui", "Do", "Le",
    "Takahashi", "Sato", "Suzuki", "Tanaka", "Yamamoto", "Nakamura", "Kobayashi",
    "Saito", "Ito", "Kato", "Watanabe", "Ono", "Mori", "Sasaki", "Aoki",
    "Yamada", "Matsumoto", "Kimura", "Sakai", "Okada",
}
# 韩语名拼音特征（中文拼音不存在这些拼写，用于识别韩语 given）
KOREAN_GIVEN_MARKERS = ("young", "seok", "hyun", "jae", "soo", "hoon", "joon",
                        "eun", "sung", "kyu", "moon", "gyu")


def is_chinese_name(family, given=""):
    """按常见中国姓氏判定华人作者；韩/日/越误判除外。"""
    if not family:
        return False
    f = family.strip().lower()
    if f not in {s.lower() for s in CHINESE_SURNAMES}:
        return False
    if f in {s.lower() for s in KOREAN_ETC_FAMILIES}:
        return False
    if given:
        g = given.replace("-", "").replace(" ", "").lower()
        if any(m in g for m in KOREAN_GIVEN_MARKERS):
            return False
    return True

_MT_CACHE = None


def _mt_cache_load():
    global _MT_CACHE
    if _MT_CACHE is None:
        p = os.path.join(DATA_DIR, "mactutor_cache.json")
        try:
            with io.open(p, encoding="utf-8") as f:
                _MT_CACHE = json.load(f)
        except Exception:
            _MT_CACHE = {}
    return _MT_CACHE


def _mt_cache_save():
    p = os.path.join(DATA_DIR, "mactutor_cache.json")
    try:
        with io.open(p, "w", encoding="utf-8") as f:
            json.dump(_MT_CACHE, f, ensure_ascii=False)
    except Exception:
        pass


def mactutor_summary(name):
    """从 MacTutor（圣安德鲁斯大学数学史项目）抓取传记，返回 (出生信息, 简介) 或 (None, None)。
    失败的词条也缓存，避免反复 404 请求。"""
    cache = _mt_cache_load()
    if name in cache:
        b, s = cache[name]
        return b or None, s or None
    if not ONLINE:
        return None, None
    last = name.split()[-1]
    url = "https://mathshistory.st-andrews.ac.uk/Biographies/%s/" % last
    txt = http_get(url, timeout=12, retries=1)
    if txt:
        if "The requested URL" in txt[:3000] and "Not Found" in txt[:3000]:
            pass
        else:
            b, s = _mt_parse(txt, name)
            cache[name] = [b or "", s or ""]
            _mt_cache_save()
            return b, s
    cache[name] = ["", ""]
    _mt_cache_save()
    return None, None


def _mt_parse(txt, name):
    """解析 MacTutor 页面文本，校验人名并提取出生与简介。"""
    text = re.sub(r"<script.*?</script>", " ", txt, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&#\d+;", "", text)
    text = re.sub(r"\s+", " ", text)
    # 人名校验：词条名应包含作者的名与姓（避免 Ben Green -> George Green 误匹配）
    nm_m = re.search(r"([A-Z][\w.\-]*(?: [A-Z][\w.\-]*){0,3})\s*Quick Info", text)
    if nm_m:
        entry = nm_m.group(1).lower()
        first, last = name.split()[0].lower(), name.split()[-1].lower()
        if last not in entry or first not in entry:
            return None, None
    born = None
    m = re.search(r"Born (.{5,110}?)\s*Summary", text)
    if m:
        born = re.sub(r"\s+", " ", m.group(1)).strip()
    summary = None
    m2 = re.search(r"Summary (.{80,700}?)(?= Biography | Previous | Additional | Mathematics Subject)", text)
    if not m2:
        m2 = re.search(r"Summary (.{80,700})", text)
    if m2:
        summary = re.sub(r"\s+", " ", m2.group(1)).strip()
    return born, summary


def build_authors(top=0):
    records = load_all()
    if not records:
        print("[error] 无数据，请先 fetch")
        return
    lines = [
        "本章收录近二十年四大顶刊发文量达两篇及以上的（非华人）作者，以及所有在四大顶刊发表过论文的华人作者；按发文量排序。每位作者给出：",
        "出生年份与求学经历、现任职单位、个人主页、主要研究方向，并列出其在本章所涉四大顶刊的全部论文；",
        "发文十篇及以上的高产作者附更详细的资料。",
        "以下资料以维基百科、MacTutor 与各人主页为准，自动抓取的简介可能不完整，",
        "\\emph{待补} 处请编者按实际情况完善。",
        "",
        "\\begin{itemize}",
    ]
    # 按 author_clusters 合并同一作者的不同名字写法后选人：
    # 华人（有四大刊发文即录）或非华人（发文≥2）；按发文量降序
    clusters = author_clusters(records)
    sel = []
    for name, es in clusters:
        cnt = len(es)
        parts = name.split()
        is_cn = is_chinese_name(parts[-1], " ".join(parts[:-1]))
        if is_cn or cnt >= 2:
            sel.append((name, es))
    sel.sort(key=lambda x: -len(x[1]))
    if top:
        sel = sel[:top]
    for k, (name, es) in enumerate(sel, 1):
        cnt = len(es)
        try:
            print("  [%d/%d] %s" % (k, len(sel), name))
        except UnicodeEncodeError:
            print("  [%d/%d] %s" % (k, len(sel), name.encode("ascii", "replace").decode("ascii")))
        nparts = name.split()
        is_cn = is_chinese_name(nparts[-1], " ".join(nparts[:-1]))
        papers = sorted(es, key=lambda x: (-x[5], x[3]))
        fields = Counter(x[4] for x in papers)
        # “其他”类放最后
        main_f = [f for f, _ in fields.most_common() if f != "其他"]
        if len(main_f) < 3:
            main_f = main_f + ["其他"] if "其他" in fields else main_f
        main_f = main_f[:3]
        yrs = [x[2] for x in papers]
        tag = "（华人）" if is_cn else ""
        lines.append(
            "\\item \\textbf{%s}（发文 %d 篇%s，%d--%d）\\\\"
            % (esc(name), cnt, tag, min(yrs), max(yrs)))
        if cnt >= 10:
            lines.append("\\emph{高产出作者：近二十年四大顶刊 %d 篇。}\\\\" % cnt)
        lines.append("研究方向：%s。" % "、".join(main_f))
        title, summ = wiki_summary(name)
        bio = clean_bio(summ, 500) if summ else ""
        if summ:
            lines.append("维基百科简介：%s" % esc(bio))
        else:
            lines.append("维基百科简介：\\emph{暂缺（当前网络无法访问维基百科，可人工补充）}。")
        # MacTutor 传记补充（官方数学史来源，含更精确的出生日期与地点）
        mt_born, mt_sum = mactutor_summary(name)
        if mt_sum:
            lines.append("传记（MacTutor 圣安德鲁斯大学数学史）：%s" % esc(clean_bio(mt_sum, 420)))
        # 个人资料：出生/求学/荣誉来自维基简介（如有）或 MacTutor，任职来自维基/OpenAlex，主页给词条链接；各项并列逐行
        det = []
        m = re.search(r"born\s+(?:in\s+)?[^.;()]*?(\d{4})", bio)
        if m:
            det.append("出生：%s 年" % m.group(1))
        elif mt_born:
            det.append("出生：%s" % mt_born)
        m = (re.search(r"(?:received|obtained|earned) (?:his|her|their) (?:PhD|doctorate|degree)[^.]*", bio)
             or re.search(r"(?:graduated|studied) (?:from|at) ([^.;]+)", bio))
        if m:
            det.append("求学：" + m.group(0).strip())
        for h in ["Fields Medal", "Abel Prize", "Breakthrough Prize", "Wolf Prize",
                  "Chern Medal", "Shaw Prize", "Nobel Prize", "Cantor Medal",
                  "Bôcher Memorial Prize", "SIAM Pioneer Prize"]:
            if h.lower() in bio.lower():
                det.append("荣誉：%s" % h)
                break
        # 任职：人工修正 > 维基简介 > OpenAlex（避免同名误匹配）
        aff = AUTHOR_AFF_FIX.get(name)
        if not aff:
            m2 = re.search(r"professor(?: of [^,;.]+)? at ([^,;.]+)", bio)
            if m2:
                aff = m2.group(1).strip()
                aff = re.sub(r"^the\s+", "", aff, flags=re.I)
            else:
                aff = oa_author_affiliation(name)
        if aff:
            det.append("任职：%s" % aff)
        if det or title:
            lines.append("个人资料：")
            lines.append("\\begin{itemize}[leftmargin=2.5em,itemsep=1pt]")
            for d in det:
                lines.append("  \\item %s" % esc(d))
            if title:
                lines.append("  \\item 主页：\\url{https://en.wikipedia.org/wiki/%s}"
                             % urllib.parse.quote(title.replace(" ", "_")))
            lines.append("\\end{itemize}")
            note = AUTHOR_NOTES.get(name)
            if note:
                # 注记中的 \\url{...} 片段不经过 esc（esc 会转义反斜杠）
                segs = re.split(r"(\\url\{[^}]*\})", note)
                note2 = "".join(seg if seg.startswith("\\url{") else esc(seg) for seg in segs)
                lines.append("注记：%s\\\\" % note2)
            lines.append("（个人趣闻与个人网站待补）\\\\")
        else:
            lines.append("个人资料：\\emph{待补}。\\\\")
        # 四大顶刊论文（全部，按被引排序）
        lines.append("四大顶刊论文（%d 篇）：" % len(papers))
        lines.append("  \\begin{itemize}")
        for name0, doi, y, jk, _, cites in papers:
            r = records.get(doi, {})
            t = clean_title(r.get("title") or "", 60)
            lines.append("  \\item %s（%d 年，%s，被引 %d 次）\\\\"
                         "\\url{https://doi.org/%s}" % (
                             esc(t), y, JOURNALS_MAP[jk]["name"], cites, esc(doi)))
        lines.append("  \\end{itemize}")
        lines.append("")
    lines.append("\\end{itemize}")
    write_tex("authors.tex", lines)
    print("[ok] authors 完成：%d 位" % len(sel))


def _given_signature(g):
    """给定名签名：纯缩写（如 'J.'、'C. E.'、'A.D.'）返回 ('abbrev', 字母集)；
    否则返回 ('full', 全名单词小写集)。用于合并同一作者的不同写法。"""
    s = re.sub(r"\s+", "", g or "")
    if re.fullmatch(r"[A-Za-z](\.[A-Za-z])*\.?", s):
        return ("abbrev", set(c.lower() for c in s if c.isalpha()))
    words = set(re.sub(r"[^A-Za-z\u00c0-\u024f ]", " ", g).lower().split())
    return ("full", words)


# 昵称/别名显式映射（词形规则无法覆盖的少数案例）：
# (family小写, given小写) -> 规范 given；如 Ben Green 与 Benjamin Green 是同一人。
AUTHOR_ALIAS = {
    ("green", "ben"): "Benjamin",
}


def author_clusters(records):
    """合并同一作者的不同名字写法（如 'J. Bourgain' 与 'Jean Bourgain'、
    'Carlos Kenig' 与 'Carlos E. Kenig'、昵称 'Ben Green' 与 'Benjamin Green'），
    返回 [(显示名, [(name, doi, year, journal, field, cites), ...])]。
    规则保守：仅合并"缩写 ↔ 全名 / 省略中间名 / 显式别名"；不同人名
    （如 Wei Zhang 与 Weiping Zhang、Chao Li 与 Chi Li）不合并。"""
    fam_data = defaultdict(list)   # family小写 -> [(given, family原文, name, doi, year, journal, field, cites)]
    for r in records.values():
        f, _ = classify(r["title"], r["abstract"])
        for a in r["authors"]:
            parts = a["name"].split()
            if not parts:
                continue
            fam_raw = parts[-1]
            fam_low = re.sub(r"[^a-z]", "", fam_raw.lower())
            giv = " ".join(parts[:-1])
            alias = AUTHOR_ALIAS.get((fam_low, giv.strip().lower()))
            if alias:
                giv = alias
            fam_data[fam_low].append((giv, fam_raw, a["name"], r["doi"], r["year"],
                                      r["journal"], f, r["cites"]))

    clusters = []
    for fam_low, entries in fam_data.items():
        full_groups = []   # [{'words': set, 'fam': 原始姓, 'entries': [...]}]
        abbrev = []        # [(given, entry)]
        for (giv, fam_raw, nm, doi, y, jk, fd, ct) in entries:
            tp, payload = _given_signature(giv)
            ent = (nm, doi, y, jk, fd, ct)
            if tp == "abbrev":
                abbrev.append((giv, ent))
            else:
                matched = None
                for g in full_groups:
                    if payload <= g["words"] or g["words"] <= payload:
                        matched = g
                        break
                if matched is None:
                    matched = {"words": set(payload), "fam": fam_raw, "entries": []}
                    full_groups.append(matched)
                matched["words"] |= payload
                matched["entries"].append(ent)
        for (giv, ent) in abbrev:
            tp2, pl2 = _given_signature(giv)
            target = None
            for g in full_groups:
                initials = set(w[0] for w in g["words"])
                if pl2 <= initials:
                    target = g
                    break
            if target is not None:
                target["entries"].append(ent)
            else:
                full_groups.append({"words": set(pl2), "fam": ent[0].split()[-1],
                                    "entries": [ent]})
        for g in full_groups:
            es = g["entries"]
            longest = max((e[0] for e in es), key=len, default="")
            disp = clean_author(longest) if longest else g["fam"]
            clusters.append((disp, es))
    return clusters


def build_author_table():
    """数学家发文统计表（全部收录作者）与华人单独统计表（作者名已合并不同写法）。"""
    records = load_all()
    if not records:
        print("[error] 无数据，请先 fetch")
        return
    clusters = author_clusters(records)
    rows = []
    for name, es in clusters:
        cnt = len(es)
        parts = name.split()
        is_cn = is_chinese_name(parts[-1], " ".join(parts[:-1]))
        if not is_cn and cnt < 2:
            continue
        per = Counter(e[3] for e in es)
        fields = Counter(e[4] for e in es)
        mf = [f for f, _ in fields.most_common() if f != "其他"]
        main_f = mf[0] if mf else "其他"
        rows.append((name, is_cn, cnt, per, main_f))
    rows.sort(key=lambda r: -r[2])

    def table_lines(title, sel_rows):
        tl = ["\\subsection*{%s}" % title,
              "（$\\bigstar$ 标记华人作者；数据为近二十年四大顶刊发文量）",
              "\\begin{footnotesize}",
              "\\setlength{\\tabcolsep}{5pt}",
              "\\begin{datalongtable}{p{3.2cm}rrrrrp{3.2cm}}",
              "\\toprule",
              "作者 & 发文 & 数学年刊 & 数学新进展 & JAMS & 数学学报 & 主要领域 \\\\",
              "\\midrule"]
        for name, is_cn, cnt, per, mf in sel_rows:
            mark = "$\\bigstar$" if is_cn else ""
            tl.append("%s%s & %d & %d & %d & %d & %d & %s \\\\"
                      % (esc(name), mark, cnt,
                         per.get("annals", 0), per.get("inventiones", 0),
                         per.get("jams", 0), per.get("acta", 0), esc(mf)))
        tl += ["\\bottomrule", "\\end{datalongtable}", "\\end{footnotesize}", ""]
        return tl

    write_tex("author_table.tex", table_lines("数学家发文统计表（全部收录作者）", rows))
    cn_rows = [r for r in rows if r[1]]
    write_tex("chinese_author_table.tex", table_lines("华人数学家发文统计表", cn_rows))
    print("[ok] author_table 完成：%d 位（华人 %d 位）" % (len(rows), len(cn_rows)))


JOURNALS_MAP = {j["key"]: j for j in JOURNALS}


# ---------------- 主入口 ----------------
def main():
    ap = argparse.ArgumentParser(description="数学四大顶刊 20 年分析脚本")
    ap.add_argument("cmd", nargs="?", default="all",
                    choices=["fetch", "stats", "authors", "all"])
    ap.add_argument("--limit", type=int, default=None, help="fetch 时每刊最多条数（测试用）")
    ap.add_argument("--top", type=int, default=0,
                    help="作者简介收录人数（默认 0 = 收录全部：发文≥2 的国外作者 + 全部华人作者）")
    ap.add_argument("--online", action="store_true",
                    help="在线抓取维基/MacTutor/OpenAlex 补充作者资料（耗时；默认离线用缓存）")
    args = ap.parse_args()
    if args.online:
        global ONLINE
        ONLINE = True

    if args.cmd in ("fetch", "all"):
        fetch(args.limit)
    if args.cmd in ("stats", "all"):
        build_stats()
    if args.cmd in ("authors", "all"):
        build_authors(args.top)
        build_author_table()


if __name__ == "__main__":
    main()
