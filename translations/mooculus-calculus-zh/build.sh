#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 qa_verify_answer_consolidation.py
for i in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error main.tex; done
