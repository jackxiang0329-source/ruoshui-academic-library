#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
xelatex -interaction=nonstopmode -halt-on-error -file-line-error RH_Proof_74p.tex
xelatex -interaction=nonstopmode -halt-on-error -file-line-error RH_Proof_74p.tex
