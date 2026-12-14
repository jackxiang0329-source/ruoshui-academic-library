#!/usr/bin/env bash
set -Eeuo pipefail
trap 'rc=$?; echo "构建失败：行号 $LINENO，退出码 $rc，命令 $BASH_COMMAND" >&2; exit "$rc"' ERR
export PYTHONUNBUFFERED=1
cd "$(dirname "$0")"
python3 audit.py --require-all-figures
export TEXINPUTS=".:../../templates/elegantbook//:"
latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
test -s main.pdf
pdfinfo main.pdf
python3 audit_pdf.py --pdf main.pdf --aux main.aux --catalog catalog.json --log main.log --output build-diagnostics/pdf-preflight.json
