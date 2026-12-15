#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
export TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}"
test -s ../../templates/elegantbook/elegantbook.cls
python3 audit.py
latexmk -gg -xelatex -bibtex -interaction=nonstopmode -halt-on-error -file-line-error -recorder main.tex
test -s main.pdf
test -s main.bbl
test -s main.blg
python3 audit.py --log main.log
if grep -nE '\b(WARN|ERROR)[[:space:]]+-' main.blg; then
  exit 1
fi
"${PDF_PYTHON:-python3}" audit.py --pdf main.pdf
pdfinfo main.pdf
pdffonts main.pdf
