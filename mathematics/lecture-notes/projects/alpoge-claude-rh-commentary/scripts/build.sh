#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
for f in tex/parts/Part_*_Editorial.tex; do
  stem="${f##*/}"; stem="${stem%.tex}"
  if [[ -f "build/$stem.pdf" && "build/$stem.pdf" -nt "$f" ]]; then
    echo "[cached] $stem"
    continue
  fi
  echo "[XeLaTeX] $stem"
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build "$f" >/dev/null
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build "$f" >/dev/null
done
for f in tex/Frontmatter_Designed.tex tex/Alpoge_Claude_QC17_编校终检与数学公式保留审计.tex; do
  stem="${f##*/}"; stem="${stem%.tex}"
  if [[ -f "build/$stem.pdf" && "build/$stem.pdf" -nt "$f" ]]; then
    echo "[cached] $stem"
    continue
  fi
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build "$f" >/dev/null
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build "$f" >/dev/null
done
python3 scripts/merge.py
if command -v pdfinfo >/dev/null 2>&1; then
  echo "[PDF] $(pdfinfo build/Alpoge_Claude_中文译注_QC17_合订阅读版.pdf | awk '/^Pages:/ {print $2}') pages"
fi
