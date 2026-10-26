#!/usr/bin/env python3
"""Static source check for the private Misiewicz Chinese translation.

Not a XeLaTeX compilation and not an independent mathematical proof audit.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
SEEN = set()

def fail(s):
    ERRORS.append(s)

def strip_comments(src):
    """Strip unescaped TeX comments, retaining line structure."""
    lines = []
    for line in src.splitlines():
        cut = len(line)
        for i, ch in enumerate(line):
            if ch != "%":
                continue
            backslashes = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                backslashes += 1
                j -= 1
            if backslashes % 2 == 0:
                cut = i
                break
        lines.append(line[:cut])
    return "\n".join(lines)


def check_local_tex_syntax(path, src):
    """Conservative lexical check, NOT a TeX parser or compilation.

    Handles control sequences and escaped braces/dollars, comments and
    begin/end nesting. Report only errors reproducible from source text.
    """
    source = strip_comments(src)
    brace_level = 0
    dollar_count = 0
    line_number = 1
    i = 0
    while i < len(source):
        char = source[i]
        if char == "\n":
            line_number += 1
            i += 1
            continue
        if char == "\\":
            i += 1
            if i < len(source) and (source[i].isalpha() or source[i] == "@"):
                while i < len(source) and (source[i].isalpha() or source[i] == "@"):
                    i += 1
            elif i < len(source):
                i += 1
            continue
        if char == "{":
            brace_level += 1
        elif char == "}":
            brace_level -= 1
            if brace_level < 0:
                fail(f"{path}:{line_number}: unmatched closing brace")
                brace_level = 0
        elif char == "$":
            dollar_count += 1
        i += 1
    if brace_level:
        fail(f"{path}: {brace_level} unclosed brace(s)")
    if dollar_count % 2:
        fail(f"{path}: odd number ({dollar_count}) of unescaped dollar signs")
    env_stack = []
    for match in re.finditer(r"\\(begin|end)\{([A-Za-z*]+)\}", source):
        kind, env = match.groups()
        if kind == "begin":
            env_stack.append(env)
        elif not env_stack:
            fail(f"{path}: \\end{{{env}}} has no matching begin")
        else:
            opened = env_stack.pop()
            if opened != env:
                fail(f"{path}: \\begin{{{opened}}} closed with \\end{{{env}}}")
    if env_stack:
        fail(f"{path}: unclosed environments: " + ", ".join(env_stack))


def read_tex(path):
    full = ROOT / path
    if not full.is_file():
        fail(f"Missing TeX include: {path}")
        return ""
    return strip_comments(full.read_text(encoding="utf-8"))

def trace_inputs(path):
    if path in SEEN:
        return
    SEEN.add(path)
    s = read_tex(path)
    for relative in re.findall(r"\\input\{([^}]+)\}", s):
        target = relative if relative.endswith(".tex") else relative + ".tex"
        trace_inputs(target)

main = read_tex("main.tex")
if r"\documentclass" not in main or "elegantbook" not in main:
    fail("ElegantBook documentclass missing")
if r"\begin{document}" not in main or r"\end{document}" not in main:
    fail("Missing document boundaries")
if r"\version{6/6 全书初译}" not in main:
    fail("Expected batch version 6/6 missing")
trace_inputs("main.tex")
alltex = []
for folder in ("chapters", "figures"):
    alltex.extend(sorted((ROOT / folder).glob("*.tex")))
text = "\n".join(strip_comments(p.read_text(encoding="utf-8")) for p in alltex)
for candidate in [ROOT / "main.tex", ROOT / "cover-design.tex", *alltex]:
    check_local_tex_syntax(str(candidate.relative_to(ROOT)), candidate.read_text(encoding="utf-8"))

for env in ("proof", "enumerate", "description", "figure", "tikzpicture", "array", "aligned", "cases", "gathered", "equation"):
    starts = len(re.findall(r"\\begin\{" + env + r"\}", text))
    ends = len(re.findall(r"\\end\{" + env + r"\}", text))
    if starts != ends:
        fail(f"Unbalanced {env}: begin={starts}, end={ends}")
labels = re.findall(r"\\label\{([^}]+)\}", text)
dups = sorted(set(k for k in labels if labels.count(k) > 1))
if dups:
    fail("Duplicate labels: " + ", ".join(dups))
# Resolve explicit \ref-family targets. Manually typed theorem numbers are not
# dynamic references, and require a separate editorial audit.
label_set = set(labels)
referenced = set(re.findall(r"\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}", text))
undefined_references = sorted(referenced - label_set)
if undefined_references:
    fail("Unresolved LaTeX references: " + ", ".join(undefined_references))
for required in ("thm:5-3", "thm:5-6", "lem:5-14", "thm:6-4", "thm:6-8", "thm:6-18", "thm:6-23", "thm:7-1", "thm:7-13", "thm:7-15", "thm:8-4", "thm:8-6", "thm:8-16", "thm:8-19"):
    if required not in labels:
        fail(f"Missing required theorem label: {required}")

EXPECTED = {
    "ch05-1-exercises.tex": (256, 18),
    "ch05-2-exercises.tex": (274, 7),
    "ch05-3-exercises.tex": (281, 13),
    "ch05-4-exercises.tex": (294, 8),
    "ch06-1-exercises.tex": (302, 14),
    "ch06-2-exercises.tex": (316, 6),
    "ch06-3-exercises.tex": (322, 8),
    "ch06-4-exercises.tex": (330, 6),
    "ch07-1-exercises.tex": (336, 3),
    "ch07-2-exercises.tex": (339, 6),
    "ch07-3-exercises.tex": (345, 10),
    "ch08-1-exercises.tex": (355, 6),
    "ch08-3-exercises.tex": (361, 6),
    "ch08-4-exercises.tex": (367, 9),
}
count_sum = 0
for filename, (start, count) in EXPECTED.items():
    s = read_tex("chapters/" + filename)
    start_match = re.search(r"\\begin\{enumerate\}\[[^\]]*start=(\d+)", s)
    if not start_match or int(start_match.group(1)) != start:
        fail(f"{filename}: expected start {start}")
    depth = 0
    actual = 0
    for token in re.finditer(r"\\begin\{enumerate\}|\\end\{enumerate\}|\\item(?=\s|\[)", s):
        match = token.group()
        if match.startswith(r"\begin"):
            depth += 1
        elif match.startswith(r"\end"):
            depth -= 1
        elif depth == 1:
            actual += 1
    if depth:
        fail(f"{filename}: unclosed enumerations")
    if actual != count:
        fail(f"{filename}: expected {count} problems, got {actual}")
    count_sum += actual


END_MATTER = [
    "chapters/ch09-hints-01.tex",
    "chapters/ch09-hints-02.tex",
    "chapters/ch09-hints-03.tex",
    "chapters/ch09-hints-04.tex",
    "chapters/ch09-hints-05.tex",
    "chapters/ch09-hints-06.tex",
    "chapters/appendix-normal-table.tex",
    "chapters/references.tex",
    "chapters/book-index.tex",
]
for item in END_MATTER:
    if item not in SEEN:
        fail(f"Missing end-matter from main.tex: {item}")
hints = "\\n".join(read_tex(f) for f in END_MATTER if "ch09-hints" in f)
authors_hints = re.findall(r"\\item\[\\textbf\{(\d+)\.", hints)
if len(authors_hints) < 100:
    fail(f"Only {len(authors_hints)} numbered chapter-9 hints detected")
reftext = read_tex("chapters/references.tex")
if len(re.findall(r"\\bibitem\{", reftext)) != 19:
    fail("Expected 19 original bibliography entries")
table = read_tex("chapters/appendix-normal-table.tex")
if "0.8&.7881" not in table or "0.8051" not in table:
    fail("Normal distribution table missing expected 0.8 row")

if "第6/6批" not in (ROOT / "progress.md").read_text(encoding="utf-8"):
    fail("Batch-6 progress entry missing")
if ERRORS:
    print("STATIC CHECK FAILED")
    for err in ERRORS:
        print("  -", err)
    sys.exit(1)
print(f"Static check OK; {len(SEEN)} included files, {len(labels)} labels, {count_sum} exercises in batches 4–5, plus book-end documents.")
print("This is not an XeLaTeX or PDF quality certificate.")
