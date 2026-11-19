#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
node qa/scripts/qa_aksoy_consolidation.js
for pass in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error aksoy_main.tex > "build_${pass}.log" 2>&1
  echo "XeLaTeX pass $pass: OK"
done
pdfinfo aksoy_main.pdf | grep -E '^Pages:|^Page size:'
