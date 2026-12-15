#!/usr/bin/env python3
r"""Static TeX graph audit for books/raffoul-difference-equations-applications-zh.

Checks nested \input/\include paths, paired environments, unique labels,
resolvable \ref/\eqref/\cref links, and bibliography/index cardinalities.
A passing result is NOT XeLaTeX compilation or mathematical correctness.
Run: python3 scripts/check_raffoul_tex_integrity.py
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'books' / 'raffoul-difference-equations-applications-zh'
INCLUDE_RE = re.compile(r'\\(?:input|include)\{([^}]+)\}')
ENV_RE = re.compile(r'\\(begin|end)\{([^}]+)\}')
LABEL_RE = re.compile(r'\\label\{([^}]+)\}')
REF_RE = re.compile(r'\\(?:eqref|ref|autoref|cref|Cref|pageref)\{([^}]+)\}')


def without_comments(source):
    """Remove TeX comments, preserving percent preceded by odd backslashes."""
    result = []
    for line in source.splitlines():
        for i, ch in enumerate(line):
            if ch != '%':
                continue
            n = 0
            j = i - 1
            while j >= 0 and line[j] == '\\':
                n += 1
                j -= 1
            if n % 2 == 0:
                line = line[:i]
                break
        result.append(line)
    return '\n'.join(result)


def audit(book):
    issues = []
    scanned = {}
    labels = {}
    references = []
    queue = [book / 'main.tex']
    equation_count = theorem_count = 0
    while queue:
        file = queue.pop(0)
        if file in scanned:
            continue
        try:
            rel = str(file.relative_to(book))
        except ValueError:
            issues.append(f'Include escapes book root: {file}')
            continue
        if not file.is_file():
            issues.append(f'Missing source: {rel}')
            continue
        source = without_comments(file.read_text(encoding='utf-8'))
        scanned[file] = rel
        equation_count += len(re.findall(r'\\begin\{equation\}', source))
        theorem_count += len(re.findall(r'\\begin\{theorem\}', source))
        for match in INCLUDE_RE.finditer(source):
            path = match.group(1)
            if '#' in path:  # Skip dynamic macro parameters.
                continue
            child = book / path
            if not child.suffix:
                child = child.with_suffix('.tex')
            queue.append(child)
        stack = []
        for m in ENV_RE.finditer(source):
            if m.group(1) == 'begin':
                stack.append(m.group(2))
            elif not stack:
                issues.append(f'{rel}: unpaired end{{{m.group(2)}}}')
            else:
                previous = stack.pop()
                if previous != m.group(2):
                    issues.append(f'{rel}: begin{{{previous}}} ended by end{{{m.group(2)}}}')
        if stack:
            issues.append(f'{rel}: unclosed environments {stack}')
        for m in LABEL_RE.finditer(source):
            name = m.group(1)
            if name in labels:
                issues.append(f'Duplicate label {name}: {labels[name]} and {rel}')
            else:
                labels[name] = rel
        for m in REF_RE.finditer(source):
            references.append((m.group(1), rel))
    for key, where in references:
        if key not in labels:
            issues.append(f'Unresolved reference {key} in {where}')
    biblio = (book / 'chapters/book-bibliography.tex').read_text(encoding='utf-8')
    nums = [int(n) for n in re.findall(r'\\textbf\{\[(\d+)\]\}', biblio)]
    if nums != list(range(1, 46)):
        issues.append('Bibliography numbering must be exactly 1..45')
    index = (book / 'chapters/book-index.tex').read_text(encoding='utf-8')
    index_count = len(re.findall(r'^\\noindent ', index, re.MULTILINE))
    if index_count != 243:
        issues.append(f'Bilingual index: expected 243 entries, got {index_count}')
    return {
        'source_files_including_main': len(scanned),
        'equation_environments': equation_count,
        'theorem_environments': theorem_count,
        'labels': len(labels),
        'cross_references': len(references),
        'bibliography_entries': len(nums),
        'index_entries': index_count,
        'issues': issues,
        'scope': 'static syntax only; no XeLaTeX or math proof certification',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book', type=Path, default=BOOK)
    args = parser.parse_args()
    result = audit(args.book.resolve())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result['issues'] else 0


if __name__ == '__main__':
    sys.exit(main())
