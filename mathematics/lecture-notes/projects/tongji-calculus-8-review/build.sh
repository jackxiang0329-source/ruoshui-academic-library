#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for cmd in xelatex biber pdfinfo; do command -v "$cmd" >/dev/null || { echo "Missing $cmd" >&2; exit 1; }; done
xelatex -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
biber gaoshu_notes
xelatex -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
xelatex -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
pdfinfo gaoshu_notes.pdf
