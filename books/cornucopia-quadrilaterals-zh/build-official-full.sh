#!/usr/bin/env bash
# True entire-book QA using the vendored official ElegantBook 4.7 class.
# This script never falls back to a ctexbook-style imitation class.
set -euo pipefail
cd "$(dirname "$0")"
test -f main.tex
test -f elegantbook.cls
test -f elegantbook-upstream-original.cls
if ! grep -q '2026/05/01' elegantbook.cls; then
  echo "ERROR: official ElegantBook 4.7 class is not installed." >&2; exit 2
fi
if ! grep -q '\\documentclass\[lang=cn\]{elegantbook}' main.tex; then
  echo "ERROR: main.tex is not using official ElegantBook Chinese mode." >&2; exit 2
fi
if command -v git >/dev/null; then
  actual="$(git hash-object elegantbook-upstream-original.cls)"
  expected="ad8bb9ce1d0669c8846cc90708901b823aedb72e"
  if [[ "$actual" != "$expected" ]]; then
    echo "ERROR: official upstream class hash mismatch: $actual" >&2; exit 2
  fi
fi
for program in xelatex pdfinfo pdftotext python3; do
  command -v "$program" >/dev/null || { echo "Missing tool: $program" >&2; exit 2; }
done
mkdir -p build
# From a clean checkout, build the same honest first-occurrence translated index as CI.
python3 tools/repage_index.py
for pass in 1 2 3; do
  echo "XeLaTeX entire book pass $pass / 3..."
  if ! xelatex -interaction=nonstopmode -file-line-error -halt-on-error -output-directory=build main.tex >"build/xelatex-pass-$pass.stdout" 2>&1; then
    tail -90 "build/xelatex-pass-$pass.stdout" >&2
    echo "FAIL: real official ElegantBook entire-book compile pass $pass" >&2
    exit 1
  fi
done
test -s build/main.pdf
pdfinfo build/main.pdf | tee build/pdfinfo.txt
pdftotext build/main.pdf build/main.txt
if grep -q 'Overfull \\hbox' build/main.log; then
  echo "FAIL: Overfull hbox needs manual pagination fixes." >&2; exit 1
fi
if grep -q -E 'There were undefined references|Reference .+ undefined' build/main.log; then
  echo "FAIL: unresolved LaTeX cross-references." >&2; exit 1
fi
echo "PASS: three rounds of real whole-book XeLaTeX and preliminary log checks."
echo "NOT YET VERIFIED: figure permissions, translation publication rights, full mathematical QA,"
echo "361 index entries with translated-book page numbers, and manual page-by-page PDF inspection."
