#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")"
export TEXINPUTS=".:../../templates/elegantbook//:"
mkdir -p build-diagnostics
trap 'rc=$?; if (( rc != 0 )); then echo "build failed (exit $rc)" >&2; if [[ -f main.log ]]; then tail -n 100 main.log >&2; fi; fi' EXIT
preflight() {
  local failed=0 item
  echo "=== TeX preflight ==="
  pwd
  for item in xelatex latexmk pdfinfo pdffonts pdftotext kpsewhich fc-match; do
    command -v "$item" || { echo "Missing command: $item" >&2; failed=1; }
  done
  xelatex --version || failed=1
  for item in elegantbook.cls ctex.sty mathtools.sty tikz.sty; do
    kpsewhich "$item" || { echo "Missing TeX file: $item" >&2; failed=1; }
  done
  fc-match 'Noto Serif CJK SC' || failed=1
  fc-match 'Noto Sans CJK SC' || failed=1
  return "$failed"
}
preflight > build-diagnostics/preflight.txt 2>&1 || { cat build-diagnostics/preflight.txt >&2; exit 1; }
cat build-diagnostics/preflight.txt
latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
test -s main.pdf
pdfinfo main.pdf
