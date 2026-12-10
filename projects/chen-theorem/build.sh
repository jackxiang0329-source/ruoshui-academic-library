#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
export TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}"
test -s ../../templates/elegantbook/elegantbook.cls
if [[ "${CHEN_SKIP_AUDIT:-0}" != 1 ]]; then
  python3 audit.py
  node cert_double_sieve.js
  node cert_buchstab.js
  node cert_fouvry.js
  node cert_merge.js
fi
latexmk -gg -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -recorder main.tex
test -s main.pdf
test -s main.bbl
test -s main.blg
python3 audit.py --log main.log
if grep -nE '\b(WARN|ERROR)[[:space:]]+-' main.blg; then exit 1; fi
pdfinfo main.pdf
pdffonts main.pdf
