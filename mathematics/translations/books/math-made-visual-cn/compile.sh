#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ ! -f figures/fig-1-1.pdf ]]; then
  bash restore_figures.sh
fi
for i in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex > "build-main-$i.log" 2>&1 ||
    { tail -70 "build-main-$i.log"; exit 1; }
done
