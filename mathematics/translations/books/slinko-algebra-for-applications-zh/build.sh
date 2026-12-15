#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for i in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error main.tex >"compile${i}.log" 2>&1 || { tail -70 "compile${i}.log"; exit 1; }
done
pdfinfo main.pdf | head -14
