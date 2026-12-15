#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error -file-line-error main_round7_only.tex > "build-r7-only-$i.log"; done
