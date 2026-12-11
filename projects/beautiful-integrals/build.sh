#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")"
export TEXINPUTS=".:../../templates/elegantbook//:"
latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
test -s main.pdf
pdfinfo main.pdf
