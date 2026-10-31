#!/usr/bin/env python3
"""Static source coverage only; does not prove mathematics or PDF compilation."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent.parent
main = (root / "main.tex").read_text(encoding="utf-8")
chapter1_questions = [
    "chapters/01-hilbert-complete.tex",
    "chapters/01-hilbert-fourier.tex",
    "chapters/01-linear-operators-a.tex",
    "chapters/01-linear-operators-b.tex",
    "chapters/01-linear-operators-c.tex",
    "chapters/01-linear-operators-d.tex",
    "chapters/01-linear-operators-f.tex",
    "chapters/01-linear-operators-g.tex",
    "chapters/01-linear-operators-h.tex",
]
chapter1_solutions = [
    "solutions/01-hilbert-complete.tex",
    "solutions/01-hilbert-fourier.tex",
    "solutions/01-linear-operators-a.tex",
    "solutions/01-linear-operators-b.tex",
    "solutions/01-linear-operators-c.tex",
    "solutions/01-linear-operators-d.tex",
    "solutions/01-linear-operators-e.tex",
    "solutions/01-linear-operators-f.tex",
    "solutions/01-linear-operators-g.tex",
    "solutions/01-linear-operators-h.tex",
    "solutions/01-linear-operators-i.tex",
]
chapter2_questions = [
    "chapters/02-complex-analytic-a.tex",
    "chapters/02-complex-analytic-b.tex",
    "chapters/02-complex-integrals-a.tex",
    "chapters/02-complex-integrals-b.tex",
    "chapters/02-complex-integrals-c.tex",
    "chapters/02-complex-conformal.tex",
]
chapter2_solutions = [
    "solutions/02-complex-analytic-a.tex",
    "solutions/02-complex-analytic-b.tex",
    "solutions/02-complex-integrals-a.tex",
    "solutions/02-complex-integrals-b.tex",
    "solutions/02-complex-integrals-c.tex",
    "solutions/02-complex-conformal.tex",
]

def check(paths, chapter, command, count):
    found = []
    for path in paths:
        source = (root / path).read_text(encoding="utf-8")
        if f"\\input{{{path}}}" not in main:
            sys.exit(f"FAIL missing main.tex input: {path}")
        pat = r"\\" + command + r"\{" + str(chapter) + r"\.(\d+)\}"
        found.extend(int(n) for n in re.findall(pat, source))
        begins = re.findall(r"\\begin\{([A-Za-z*]+)\}", source)
        ends = re.findall(r"\\end\{([A-Za-z*]+)\}", source)
        if sorted(begins) != sorted(ends):
            sys.exit(f"FAIL environment counts: {path}")
    expected = list(range(1, count + 1))
    if found != expected:
        sys.exit(f"FAIL Chapter {chapter} {command} sequence: {found}; expected {expected}")
    return len(found)

chapter3_questions = [
    "chapters/03-fourier-basics-a.tex",
    "chapters/03-fourier-basics-b.tex",
    "chapters/03-fourier-operators.tex",
    "chapters/03-distributions-a.tex",
    "chapters/03-distributions-b.tex",
    "chapters/03-distributions-c.tex",
    "chapters/03-distributions-d.tex",
    "chapters/03-distributions-e.tex",
    "chapters/03-distributions-f.tex",
    "chapters/03-distributions-g.tex",
    "chapters/03-distributions-h.tex",
    "chapters/03-operators-cont.tex",
    "chapters/03-ode-greens-a.tex",
    "chapters/03-ode-greens-b.tex",
    "chapters/03-ode-greens-c.tex",
    "chapters/03-ode-greens-d.tex",
    "chapters/03-spatial-boundary-a.tex",
    "chapters/03-linear-systems-a.tex",
    "chapters/03-linear-systems-b.tex",
    "chapters/03-pde-heat-a.tex",
    "chapters/03-pde-wave-a.tex",
    "chapters/03-pde-laplace-a.tex",
    "chapters/03-laplace-a.tex",
    "chapters/03-laplace-b.tex",
    "chapters/03-laplace-c.tex",
]
chapter3_solutions = [
    "solutions/03-fourier-basics-a.tex",
    "solutions/03-fourier-basics-b.tex",
    "solutions/03-fourier-operators.tex",
    "solutions/03-distributions-a.tex",
    "solutions/03-distributions-b.tex",
    "solutions/03-distributions-c.tex",
    "solutions/03-distributions-d1.tex",
    "solutions/03-distributions-d2.tex",
    "solutions/03-distributions-d3.tex",
    "solutions/03-distributions-d4.tex",
    "solutions/03-distributions-e1.tex",
    "solutions/03-distributions-e2.tex",
    "solutions/03-distributions-f.tex",
    "solutions/03-distributions-g1.tex",
    "solutions/03-distributions-g2.tex",
    "solutions/03-distributions-g3.tex",
    "solutions/03-distributions-h.tex",
    "solutions/03-operators-cont-a.tex",
    "solutions/03-operators-cont-b.tex",
    "solutions/03-ode-greens-a.tex",
    "solutions/03-ode-greens-b1.tex",
    "solutions/03-ode-greens-b2.tex",
    "solutions/03-ode-greens-c.tex",
    "solutions/03-ode-greens-d1.tex",
    "solutions/03-ode-greens-d2.tex",
    "solutions/03-spatial-boundary-a.tex",
    "solutions/03-linear-systems-a.tex",
    "solutions/03-linear-systems-b.tex",
    "solutions/03-linear-systems-c.tex",
    "solutions/03-pde-heat-a.tex",
    "solutions/03-pde-wave-a.tex",
    "solutions/03-pde-laplace-a.tex",
    "solutions/03-laplace-a.tex",
    "solutions/03-laplace-b.tex",
    "solutions/03-laplace-c.tex",
]
q1 = check(chapter1_questions, 1, "Pb", 132)
s1 = check(chapter1_solutions, 1, "Sol", 132)
q2 = check(chapter2_questions, 2, "Pb", 48)
s2 = check(chapter2_solutions, 2, "Sol", 48)
q3 = check(chapter3_questions, 3, "Pb", 131)
s3 = check(chapter3_solutions, 3, "Sol", 131)

chapter4_questions = [
    "chapters/04-groups-basic-a.tex",
    "chapters/04-groups-basic-b.tex",
    "chapters/04-lie-a.tex",
    "chapters/04-lie-b.tex",
    "chapters/04-representations-a.tex",
    "chapters/04-physics-symmetry-a.tex",
    "chapters/04-physics-symmetry-b.tex",
]
chapter4_solutions = [
    "solutions/04-groups-basic-a.tex",
    "solutions/04-groups-basic-b.tex",
    "solutions/04-lie-a.tex",
    "solutions/04-lie-b.tex",
    "solutions/04-representations-a.tex",
    "solutions/04-physics-symmetry-a.tex",
    "solutions/04-physics-symmetry-b.tex",
]
q4 = check(chapter4_questions, 4, "Pb", 39)
s4 = check(chapter4_solutions, 4, "Sol", 39)

print(f"PASS: Chapter 1 {q1} questions/{s1} solutions; Chapter 2 {q2} questions/{s2} solutions; Chapter 3 {q3} questions/{s3} solutions; Chapter 4 {q4} questions/{s4} solutions.")


# The original author's answer appendix is intentionally sparse:
# do not treat its absence of a question number as a missing original answer.
author_path = "appendices/author-answers-ch1-a.tex"
if f"\\input{{{author_path}}}" not in main:
    sys.exit("FAIL missing author answer appendix main.tex input")
original = (root / author_path).read_text(encoding="utf-8")
original_ids = [int(x) for x in re.findall(r"\\subsection\*\{作者答案（1\.(\d+)）\}", original)]
expected_author_ids = [2,3,4,5,6,7,11,12,13,14,16,17,18,19,20,22,23,24,25]
if original_ids != expected_author_ids:
    sys.exit(f"FAIL original author answer entries: {original_ids}")
print(f"PASS original Answers and Solutions entries in source pp.145–148: {len(original_ids)}")

author_path_b = "appendices/author-answers-ch1-b.tex"
if f"\\input{{{author_path_b}}}" not in main:
    sys.exit("FAIL missing author answer appendix segment b main.tex input")
author_b = (root / author_path_b).read_text(encoding="utf-8")
ids_b = [int(x) for x in re.findall(r"\\subsection\*\{作者答案（1\.(\d+)）\}", author_b)]
expected_b = [26,27,29,30,31,32,33,34,38,39,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58]
if ids_b != expected_b:
    sys.exit(f"FAIL author's original answer segment b entries: {ids_b}")
print(f"PASS first author answer excerpts: {len(original_ids) + len(ids_b)} original entries")

# Full sparse original-author-answer and bibliography coverage.
import runpy
runpy.run_path(str(root / 'scripts/check_author_answers.py'))

# Original source numbered figures (static link check).
runpy.run_path(str(root / 'scripts/check_source_figures.py'))

# Whole-repository TeX smoke test (not a compiler).
runpy.run_path(str(root / 'scripts/check_tex_syntax.py'))

# Reader-facing editorial language audit; strict mode is a separate release gate.
runpy.run_path(str(root / 'scripts/check_editorial.py'), run_name='__main__')
