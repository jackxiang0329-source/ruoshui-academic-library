#!/usr/bin/env python3
"""Static source check for the private Misiewicz Chinese translation.

Not a XeLaTeX compilation and not an independent mathematical proof audit.
"""
from pathlib import Path
import hashlib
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


MERGED_CHAPTER_SOURCES = {
    "ch01.tex": ["ch01.tex", "ch01-exercises.tex"],
    "ch08.tex": ["ch08-1.tex","ch08-1-exercises.tex","ch08-2.tex","ch08-3.tex","ch08-3-exercises.tex","ch08-4.tex","ch08-4-exercises.tex"],
    "ch07.tex": ["ch07-1.tex","ch07-1-exercises.tex","ch07-2.tex","ch07-2-exercises.tex","ch07-3.tex","ch07-3-exercises.tex"],
    "ch06.tex": ["ch06-1.tex","ch06-1-exercises.tex","ch06-2.tex","ch06-2-exercises.tex","ch06-3.tex","ch06-3-exercises.tex","ch06-4.tex","ch06-4-exercises.tex"],
    "ch05.tex": ["ch05-1.tex","ch05-1-exercises.tex","ch05-2.tex","ch05-2-exercises.tex","ch05-3.tex","ch05-3-exercises.tex","ch05-4.tex","ch05-4-exercises.tex"],
    "ch04.tex": ["ch04-1.tex","ch04-1-exercises.tex","ch04-2.tex","ch04-2-exercises.tex","ch04-3.tex","ch04-3-exercises.tex","ch04-4.tex","ch04-4-exercises.tex","ch04-5.tex","ch04-5-exercises.tex"],
    "ch03.tex": ["ch03-1.tex","ch03-1-exercises.tex","ch03-2.tex","ch03-2-exercises.tex","ch03-3.tex","ch03-3-exercises.tex","ch03-4.tex","ch03-4-exercises.tex","ch03-5.tex","ch03-6.tex","ch03-6-exercises.tex","ch03-7.tex","ch03-7-exercises.tex"],
    "ch02.tex": ["ch02-1.tex","ch02-2.tex","ch02-3.tex","ch02-4.tex","ch02-4-exercises.tex","ch02-5.tex","ch02-5-exercises.tex","ch02-6.tex","ch02-6-exercises.tex","ch02-7.tex","ch02-7-exercises.tex","ch02-8.tex","ch02-8-exercises.tex","ch02-9.tex","ch02-9-exercises.tex","ch02-10.tex","ch02-10-exercises.tex"],
}


# Exact legacy-source reader for chapter compaction; does not affect XeLaTeX.
LEGACY_MATTER = {
    "chapters/preface.tex": ("chapters/frontmatter-combined.tex", "3ac6d5e207a804315b256d398c54302d6e988147"),
    "chapters/notation-and-terms.tex": ("chapters/frontmatter-combined.tex", "c7144cbc20fb9674020dac25e7e8ee95d0c10f7f"),
    "chapters/appendix-normal-table.tex": ("chapters/appendix-references-combined.tex", "bea98332a7ea9ce075ef5d124f89c1f5c64cd4be"),
    "chapters/references.tex": ("chapters/appendix-references-combined.tex", "ba6c29deb7ee09854ccd349db5317dadedd7ccf2"),
}


def read_legacy_matter(path):
    bundle, expected_sha = LEGACY_MATTER[path]
    name = Path(path).name
    source = (ROOT / bundle).read_text(encoding="utf-8")
    start = f"% --- BEGIN LEGACY {name} BLOB {expected_sha} ---\n"
    end = f"% --- END LEGACY {name} ---"
    assert source.count(start) == 1 and source.count(end) == 1, path
    a = source.index(start) + len(start)
    b = source.index(end, a)
    wrapped = source[a:b]
    assert wrapped.endswith("\n\n"), ("missing separator LF", path)
    original = wrapped[:-1]
    data = original.encode("utf-8")
    actual = hashlib.sha1(
        b"blob " + str(len(data)).encode("ascii") + b"\0" + data
    ).hexdigest()
    assert actual == expected_sha, ("historical Git blob mismatch", path)
    assert not (ROOT / path).exists(), ("obsolete split file still exists", path)
    return strip_comments(original)


def read_tex(path):
    if path in LEGACY_MATTER:
        return read_legacy_matter(path)
    full = ROOT / path
    if full.is_file():
        return strip_comments(full.read_text(encoding="utf-8"))
    if re.fullmatch(r"chapters/ch\d\d-[^/]+\.tex", path):
        filename = Path(path).name
        for bundle, source_names in MERGED_CHAPTER_SOURCES.items():
            if filename not in source_names:
                continue
            source = (ROOT / "chapters" / bundle).read_text(encoding="utf-8")
            start = "% --- BEGIN ORIGINAL " + filename + " ---"
            end = "% --- END ORIGINAL " + filename + " ---"
            matches = re.findall(
                r"(?ms)^" + re.escape(start) + r"\n(.*?)^"
                + re.escape(end) + r"$", source,
            )
            if len(matches) != 1:
                fail(f"Broken TeX provenance: {path}")
                return ""
            return strip_comments(matches[0])
    fail(f"Missing TeX include: {path}")
    return ""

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
if r"\input{cover-design.tex}" not in main:
    fail("Typeset cover source is not included in main.tex")
if r"\frontmatter" not in main or r"\mainmatter" not in main:
    fail("Publication main.tex must separate front matter and main matter")
if r"\makeindex" not in main or r"\printindex" not in main:
    fail("Dynamic Chinese page index is not enabled")
if r"\input{chapters/book-index" in main:
    fail("Do not typeset the legacy index of original English page numbers")
trace_inputs("main.tex")
for old_path in LEGACY_MATTER:
    read_legacy_matter(old_path)  # audit all four original Git blobs

for consolidated, fragments in MERGED_CHAPTER_SOURCES.items():
    bundle = ROOT / "chapters" / consolidated
    if not bundle.is_file():
        fail(f"Missing consolidated chapter: {consolidated}")
        continue
    content = bundle.read_text(encoding="utf-8")
    begins = re.findall(r"(?m)^% --- BEGIN ORIGINAL ([^\n]+\.tex) ---$", content)
    ends = re.findall(r"(?m)^% --- END ORIGINAL ([^\n]+\.tex) ---$", content)
    if begins != fragments or ends != fragments:
        fail(f"Missing, duplicated or reordered original sections: {consolidated}")
    if len(re.findall(r"\\chapter\{", strip_comments(content))) != 1:
        fail(f"Missing or duplicate chapter title: {consolidated}")

# Preserve every original numbered exercise source after the chapter merge.
chapter2_source = (ROOT / "chapters/ch02.tex").read_text(encoding="utf-8")
original_parts = re.findall(
    r"(?m)^% --- BEGIN ORIGINAL (ch02-[^\n]+\.tex) ---$", chapter2_source
)
closing_parts = re.findall(
    r"(?m)^% --- END ORIGINAL (ch02-[^\n]+\.tex) ---$", chapter2_source
)
if original_parts != MERGED_CHAPTER_SOURCES["ch02.tex"] or closing_parts != original_parts:
    fail("Chapter 2 provenance markers missing, duplicated or out of order")
if len(re.findall(r"\\chapter\{", strip_comments(chapter2_source))) != 1:
    fail("Chapter 2 has missing or duplicated chapter title")

alltex = []
for folder in ("chapters", "figures"):
    alltex.extend(sorted((ROOT / folder).glob("*.tex")))
text = "\n".join(strip_comments(p.read_text(encoding="utf-8")) for p in alltex)
for candidate in [ROOT / "main.tex", ROOT / "cover-design.tex", *alltex]:
    check_local_tex_syntax(str(candidate.relative_to(ROOT)), candidate.read_text(encoding="utf-8"))

# Publication-facing content must not contain internal QA workflow directions.
# Keep mathematically necessary editorial notes; scan rendered text only, not
# TeX comments or separate QA files.
DRAFT_PROCESS_PHRASES = (
    "见质检台账", "见质量台账", "本轮尚未", "尚待核验",
    "留待下一轮", "本次质检", "译稿待核", "草稿占位",
    "等待终审", "后续五批", "不把它当成已核验",
)
for candidate in [ROOT / "main.tex", ROOT / "cover-design.tex", *alltex]:
    visible_source = strip_comments(candidate.read_text(encoding="utf-8"))
    for phrase in DRAFT_PROCESS_PHRASES:
        if phrase in visible_source:
            fail(f"{candidate.relative_to(ROOT)}: publication text contains QA phrase {phrase!r}")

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
index_entries = re.findall(r"\\index\{([^}]+)\}", text)
if len(index_entries) < 60:
    fail(f"Chinese dynamic index has only {len(index_entries)} entries; check coverage")

for required in ("thm:5-3", "thm:5-6", "lem:5-14", "thm:6-4", "thm:6-8", "thm:6-18", "thm:6-23", "thm:7-1", "thm:7-13", "thm:7-15", "thm:8-4", "thm:8-6", "thm:8-16", "thm:8-19"):
    if required not in labels:
        fail(f"Missing required theorem label: {required}")

# Complete exercise inventory, including exercises embedded in §§2.1–2.3.
# (filename, first printed number, number of top-level problems)
EXERCISE_GROUPS = [
    ("ch01-exercises.tex", 1, 26),
    ("ch02-1.tex", 27, 7),  # manually labelled description items
    ("ch02-2.tex", 34, 6),
    ("ch02-3.tex", 40, 11),
    ("ch02-4-exercises.tex", 51, 3),
    ("ch02-5-exercises.tex", 54, 30),
    ("ch02-6-exercises.tex", 84, 13),
    ("ch02-7-exercises.tex", 97, 16),
    ("ch02-8-exercises.tex", 113, 14),
    ("ch02-9-exercises.tex", 127, 12),
    ("ch02-10-exercises.tex", 139, 6),
    ("ch03-1-exercises.tex", 145, 9),
    ("ch03-2-exercises.tex", 154, 10),
    ("ch03-3-exercises.tex", 164, 7),
    ("ch03-4-exercises.tex", 171, 13),
    ("ch03-6-exercises.tex", 184, 14),
    ("ch03-7-exercises.tex", 198, 25),
    ("ch04-1-exercises.tex", 223, 6),
    ("ch04-2-exercises.tex", 229, 11),
    ("ch04-3-exercises.tex", 240, 6),
    ("ch04-4-exercises.tex", 246, 5),
    ("ch04-5-exercises.tex", 251, 5),
    ("ch05-1-exercises.tex", 256, 18),
    ("ch05-2-exercises.tex", 274, 7),
    ("ch05-3-exercises.tex", 281, 13),
    ("ch05-4-exercises.tex", 294, 8),
    ("ch06-1-exercises.tex", 302, 14),
    ("ch06-2-exercises.tex", 316, 6),
    ("ch06-3-exercises.tex", 322, 8),
    ("ch06-4-exercises.tex", 330, 6),
    ("ch07-1-exercises.tex", 336, 3),
    ("ch07-2-exercises.tex", 339, 6),
    ("ch07-3-exercises.tex", 345, 10),
    ("ch08-1-exercises.tex", 355, 6),
    ("ch08-3-exercises.tex", 361, 6),
    ("ch08-4-exercises.tex", 367, 9),
]

def count_exercise_items(filename):
    src = read_tex("chapters/" + filename)
    if filename.startswith("ch02-") and not filename.endswith("-exercises.tex"):
        marker = r"\subsection{习题}"
        if marker not in src:
            fail(f"{filename}: exercise subsection not found")
            return 0, []
        src = src.split(marker, 1)[1]

    if filename == "ch02-1.tex":
        match = re.search(
            r"\\begin\{description\}(?:\[[^\]]*\])?(.*?)\\end\{description\}",
            src, re.S,
        )
        if not match:
            fail(f"{filename}: numbered exercise description missing")
            return 0, []
        numbers = [int(x) for x in re.findall(r"\\item\[(\d+)\.\]", match.group(1))]
        return len(numbers), numbers

    first = re.search(r"\\begin\{enumerate\}(\[[^\]]*\])?", src)
    if not first:
        fail(f"{filename}: enumerated exercise list missing")
        return 0, []
    options = first.group(1) or ""
    explicit_start = re.search(r"\bstart\s*=\s*(\d+)", options)
    item_start = int(explicit_start.group(1)) if explicit_start else 1

    depth = 0
    count = 0
    for token in re.finditer(r"\\begin\{enumerate\}|\\end\{enumerate\}|\\item(?=\s|\[)", src):
        value = token.group()
        if value.startswith(r"\begin"):
            depth += 1
        elif value.startswith(r"\end"):
            depth -= 1
            if depth < 0:
                fail(f"{filename}: exercise enumerate closes without opening")
                depth = 0
        elif depth == 1:
            count += 1
    if depth:
        fail(f"{filename}: exercise enumerate remains open (depth={depth})")
    return count, list(range(item_start, item_start + count))

all_exercise_numbers = []
expected_next = 1
for filename, start, expected_count in EXERCISE_GROUPS:
    if start != expected_next:
        fail(f"Exercise inventory gap: expected first {expected_next}, got {start} in {filename}")
    actual_count, actual_numbers = count_exercise_items(filename)
    if actual_count != expected_count:
        fail(f"{filename}: expected {expected_count} top-level problems, got {actual_count}")
    expected_numbers = list(range(start, start + expected_count))
    if actual_numbers != expected_numbers:
        fail(f"{filename}: expected numbers {start}–{start + expected_count - 1}; got {actual_numbers}")
    all_exercise_numbers.extend(actual_numbers)
    expected_next = start + expected_count

if all_exercise_numbers != list(range(1, 376)):
    fail("Exercise numbering is not the exact uninterrupted sequence 1–375")
count_sum = len(all_exercise_numbers)


END_MATTER = [
    "chapters/ch09-hints.tex",
    "chapters/appendix-references-combined.tex",
]
for item in END_MATTER:
    if item not in SEEN:
        fail(f"Missing end-matter from main.tex: {item}")
hints_source = (ROOT / "chapters/ch09-hints.tex").read_text(encoding="utf-8")
hints_pages = re.findall(r"(?m)^% --- BEGIN ORIGINAL (ch09-hints-\d\d\.tex) ---$", hints_source)
assert hints_pages == [f"ch09-hints-{i:02}.tex" for i in range(1, 7)]
assert len(re.findall(r"(?m)^% --- END ORIGINAL (ch09-hints-\d\d\.tex) ---$", hints_source)) == 6
hints = "\n".join(read_tex(f) for f in END_MATTER if "ch09-hints" in f)
authors_hints = re.findall(r"\\item\[\\textbf\{(\d+)\.", hints)
if len(authors_hints) < 100:
    fail(f"Only {len(authors_hints)} numbered chapter-9 hints detected")
reftext = read_tex("chapters/references.tex")
if len(re.findall(r"\\bibitem\{", reftext)) != 19:
    fail("Expected 19 original bibliography entries")
table = read_tex("chapters/appendix-normal-table.tex")
if "0.8&.7881" not in table or "&.8051&" not in table:
    fail("Normal distribution table missing expected 0.8 row")

if ERRORS:
    print("STATIC CHECK FAILED")
    for err in ERRORS:
        print("  -", err)
    sys.exit(1)
print(f"Static check OK; {len(SEEN)} included files, {len(labels)} labels, all {count_sum} exercises numbered 1–375, plus book-end documents.")
print("This is not an XeLaTeX or PDF quality certificate.")
