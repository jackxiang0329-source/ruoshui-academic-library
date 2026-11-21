#!/usr/bin/env python3
"""Zorich Natural Sciences addendum structural QA (not mathematical certification)."""
from __future__ import annotations
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXT = {"A": ("extensions-part-i.tex", 12),
       "B": ("extensions-part-ii.tex", 14),
       "C": ("extensions-part-iii.tex", 16)}
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")

def check_tex(name: str, contents: str) -> None:
    braces = 0
    display = 0
    inline = 0
    for line_number, line in enumerate(contents.splitlines(), 1):
        i = 0
        while i < len(line):
            char = line[i]
            if char == "%":
                break
            if char == "\\" and i + 1 < len(line):
                escaped = line[i + 1]
                if escaped == "[":
                    display += 1
                elif escaped == "]":
                    display -= 1
                    if display < 0:
                        raise AssertionError(f"{name}:{line_number} unexpected display close")
                i += 2
                continue
            if char == "{":
                braces += 1
            elif char == "}":
                braces -= 1
                if braces < 0:
                    raise AssertionError(f"{name}:{line_number} unexpected brace")
            elif char == "$":
                inline ^= 1
            i += 1
    if (braces, display, inline) != (0, 0, 0):
        raise AssertionError(f"{name}: unbalanced delimiters {braces}, {display}, {inline}")

def structural_checks() -> None:
    sources = ["main.tex", "solutions.tex"] + [x[0] for x in EXT.values()]
    for filename in sources:
        contents = (ROOT / filename).read_text(encoding="utf-8")
        if CONTROL.search(contents):
            raise AssertionError(f"control character in {filename}")
        check_tex(filename, contents)
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    for filename in sources[1:]:
        if "\\input{" + filename + "}" not in main:
            raise AssertionError(f"missing input {filename}")
    if main.count(r"\begin{document}") != 1 or main.count(r"\end{document}") != 1:
        raise AssertionError("main.tex document boundary broken")
    original = (ROOT / "solutions.tex").read_text(encoding="utf-8")
    originals = [int(x) for x in re.findall(r"\\section\*\{习题 (\d+)：", original)]
    if originals != list(range(1, 11)):
        raise AssertionError(f"original §2.7 exercises: {originals}")
    if "质量流率" not in original or "Poiseuille" not in original:
        raise AssertionError("critical §2.7 exercise 5 erratum is missing")
    for group, (filename, count) in EXT.items():
        src = (ROOT / filename).read_text(encoding="utf-8")
        pattern = r"\\subsection\*\{拓展 " + group + r"-(\d{2})："
        numbers = [int(x) for x in re.findall(pattern, src)]
        if numbers != list(range(1, count + 1)):
            raise AssertionError(f"extension {group} numbering: {numbers}")
        if src.count(r"\paragraph{解答}") != count:
            raise AssertionError(f"extension {group}: missing complete solution blocks")
        if "原创" not in src:
            raise AssertionError(f"extension {group}: missing origin disclaimer")

def numerical_checks() -> None:
    G = 6.67e-11
    c = 2.997925e8
    h = 6.625e-34
    values = (
        (math.sqrt(h*G/c**3), 4.050e-35),
        (math.sqrt(h*G/c**5), 1.351e-43),
        (math.sqrt(h*c/G), 5.457e-8),
    )
    for calculated, printed in values:
        if abs(calculated/printed - 1) >= 0.001:
            raise AssertionError("Planck unit dimensional-numeric check failed")
    low, high = 2.0, 3.0
    for _ in range(80):
        mid = (low + high)/2
        if 3*(1-math.exp(-mid)) - mid > 0:
            low = mid
        else:
            high = mid
    if abs((low+high)/2 - 2.821439372122) > 1e-10:
        raise AssertionError("Planck frequency peak root incorrect")
    if 0.99**1000 >= 0.001:
        raise AssertionError("high-dimensional shell calculation incorrect")
    if abs((1-1/1000)**1000-math.exp(-1)) >= 0.0002:
        raise AssertionError("exponential shell limit incorrect")
    if -2*(0.5*math.log2(0.5)) != 1:
        raise AssertionError("binary entropy endpoint incorrect")

if __name__ == "__main__":
    try:
        structural_checks()
        numerical_checks()
    except (AssertionError, OSError, ValueError, UnicodeError) as exc:
        print("QA FAIL:", exc, file=sys.stderr)
        sys.exit(1)
    print("QA PASS: 10 book exercises + 42 labeled original extensions; "
          "TeX basic syntax and numeric spot checks passed; "
          "NOT an independent mathematics or PDF certification.")
