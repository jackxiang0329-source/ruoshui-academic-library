#!/usr/bin/env python3
"""Structural + numerical checks for Zorich 2011 companion.

The tests confirm source consistency; they do not certify mathematical
proofs, PDF rendering, source fidelity, or publication rights.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {
    "A": ("extensions-part-i.tex", 12, "拓展"),
    "B": ("extensions-part-ii.tex", 14, "拓展"),
    "C": ("extensions-part-iii.tex", 16, "拓展"),
    "D": ("extensions-part-iv.tex", 20, "深化"),
    "E": ("extensions-part-v.tex", 18, "深化"),
    "F": ("extensions-part-vi.tex", 18, "深化"),
}
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


def check_tex(name: str, src: str) -> None:
    """Conservative TeX bracket checks, not a substitute for compilation."""
    braces = displays = dollars = 0
    for lineno, line in enumerate(src.splitlines(), 1):
        i = 0
        while i < len(line):
            ch = line[i]
            if ch == "%":
                break
            if ch == "\\" and i + 1 < len(line):
                nxt = line[i + 1]
                if nxt == "[":
                    displays += 1
                elif nxt == "]":
                    displays -= 1
                    if displays < 0:
                        raise AssertionError(f"{name}:{lineno}: unmatched display close")
                i += 2
                continue
            if ch == "{":
                braces += 1
                if braces < 0:
                    raise AssertionError(f"{name}:{lineno}: braces invalid")
            elif ch == "}":
                braces -= 1
                if braces < 0:
                    raise AssertionError(f"{name}:{lineno}: braces invalid")
            elif ch == "$":
                dollars ^= 1
            i += 1
    if (braces, displays, dollars) != (0, 0, 0):
        raise AssertionError(
            f"{name}: unbalanced braces/displays/inline math: "
            f"{braces}/{displays}/{dollars}"
        )


def structure() -> None:
    all_tex = ["main.tex", "solutions.tex"] + [x[0] for x in SECTIONS.values()]
    for filename in all_tex:
        src = (ROOT / filename).read_text(encoding="utf-8")
        if CONTROL.search(src):
            raise AssertionError(f"{filename}: forbidden control character")
        check_tex(filename, src)

    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    if main.count(r"\begin{document}") != 1 or main.count(r"\end{document}") != 1:
        raise AssertionError("main.tex must contain exactly one document")
    for filename in all_tex[1:]:
        fragment = r"\input{" + filename + "}"
        if main.count(fragment) != 1:
            raise AssertionError(f"wrong entrypoint count for {filename}")

    src = (ROOT / "solutions.tex").read_text(encoding="utf-8")
    original = [int(i) for i in re.findall(r"\\section\*\{习题 (\d+)：", src)]
    if original != list(range(1, 11)):
        raise AssertionError(f"source §2.7 exercise numbering: {original}")
    if ("质量流率" not in src or "Poiseuille" not in src
            or "频率" not in src):
        raise AssertionError("original source erratum / spectral warning missing")

    total = 0
    for group, (filename, expected, heading) in SECTIONS.items():
        body = (ROOT / filename).read_text(encoding="utf-8")
        pattern = rf"\\subsection\*\{{{heading} {group}-(\d{{2}})："
        ids = [int(i) for i in re.findall(pattern, body)]
        if ids != list(range(1, expected + 1)):
            raise AssertionError(f"wrong group {group} numbering: {ids}")
        answers = body.count(r"\paragraph{解答}")
        if answers != expected:
            raise AssertionError(f"group {group}: {answers} solutions for {expected} problems")
        if "原创" not in body:
            raise AssertionError(f"group {group}: missing provenance disclaimer")
        total += expected

    if total != 98 or 10 + total != 108:
        raise AssertionError(f"unexpected total 10+{total}")

    for filename in ("README.md", "source-map.md", "quality-check.md", "progress.md"):
        if not (ROOT / filename).is_file():
            raise AssertionError(f"missing {filename}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "108" not in readme or "56" not in readme or "原创" not in readme:
        raise AssertionError("README has not recorded latest 108/56 status")


def numerical_spots() -> None:
    # Book exercise 10 uses h rather than hbar.
    h, G, c = 6.625e-34, 6.67e-11, 2.997925e8
    for actual, approx in (
        (math.sqrt(h*G/c**3), 4.050e-35),
        (math.sqrt(h*G/c**5), 1.351e-43),
        (math.sqrt(h*c/G), 5.457e-8),
    ):
        if abs(actual / approx - 1) >= 1e-3:
            raise AssertionError("Planck units mismatch")

    # Book exercise 9: positive frequency-spectrum maximum.
    lo, hi = 2., 3.
    for _ in range(85):
        mid = (lo + hi) / 2
        if 3 * (1 - math.exp(-mid)) - mid > 0:
            lo = mid
        else:
            hi = mid
    if abs((lo + hi) / 2 - 2.821439372122) > 1e-10:
        raise AssertionError("blackbody positive-frequency peak mismatch")

    # E-05: fourth moment and sample-distance variance.
    second = 2 / 3
    fourth = 2 / 5 + 6 / 9
    if abs((fourth - second**2) - 28 / 45) > 1e-12:
        raise AssertionError("cube distance variance calculation mismatch")

    # E-02/E-03 Chernoff exponents are strictly positive for 0 < d < 1.
    for d in (0.1, 0.25, 0.75):
        if not d - math.log1p(d) > 0:
            raise AssertionError("upper chi-square exponent invalid")
        if not -d - math.log1p(-d) > 0:
            raise AssertionError("lower chi-square exponent invalid")

    # D-09: phase-speed minimizer and D-05 capillary scale.
    for g, rho, sigma in ((9.81, 1000., 0.072), (1., 2., 3.)):
        k = math.sqrt(rho * g / sigma)
        v_sq = g / k + sigma * k / rho
        expected = 2 * math.sqrt(g * sigma / rho)
        if abs(v_sq / expected - 1) > 1e-12:
            raise AssertionError("deep-water minimum phase speed incorrect")

    # F-18: arithmetic-geometric-mean entropy production.
    for t1, t2 in ((100., 300.), (300., 300.), (1., 10000.)):
        tf = (t1 + t2) / 2
        entropy = math.log(tf/t1) + math.log(tf/t2)
        if entropy < -1e-12:
            raise AssertionError("two-body equilibrium entropy decreased")

    # An independent probability identity from previous B-series.
    if abs((1 - 1 / 1000)**1000 - math.exp(-1)) > 2e-4:
        raise AssertionError("high-dimensional shell limit incorrect")


def main() -> int:
    structure()
    numerical_spots()
    print("SOURCE QA OK: original 10; A=12 B=14 C=16 D=20 E=18 F=18;"
          " total 108 including 98 author-original exercises."
          " NO mathematical proof / LaTeX build / PDF certification.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AssertionError, ValueError, OSError, UnicodeError) as error:
        print("SOURCE QA FAIL:", error, file=sys.stderr)
        sys.exit(1)
