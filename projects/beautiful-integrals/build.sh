#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")"
export TEXINPUTS=".:../../templates/elegantbook//:"
mkdir -p build-diagnostics
trap 'rc=$?; if (( rc != 0 )); then echo "build failed (exit $rc)" >&2; if [[ -f main.log ]]; then tail -n 100 main.log >&2; fi; fi' EXIT
{
  echo "=== TeX preflight ==="
  pwd
  command -v xelatex
  command -v latexmk
  command -v pdfinfo
  xelatex --version
  kpsewhich elegantbook.cls
  kpsewhich ctex.sty
  kpsewhich mathtools.sty
  kpsewhich tikz.sty
  fc-match 'Noto Serif CJK SC'
  fc-match 'Noto Sans CJK SC'
} > build-diagnostics/preflight.txt 2>&1 || { cat build-diagnostics/preflight.txt >&2; exit 1; }
cat build-diagnostics/preflight.txt
latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
test -s main.pdf
pdfinfo main.pdf
