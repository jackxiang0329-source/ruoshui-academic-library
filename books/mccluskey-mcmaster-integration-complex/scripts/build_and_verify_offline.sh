#!/usr/bin/env bash
# Reproducible local/WSL full-book build when GitHub-hosted Actions
# cannot provision runners before executing any workflow step.
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
export LC_ALL="${LC_ALL:-C.UTF-8}"

check_program() {
  command -v "$1" >/dev/null 2>&1 || {
    echo "Missing tool: $1. Install Python 3, TeX Live+latexmk and poppler-utils." >&2
    exit 2
  }
}
for cmd in python3 xelatex latexmk pdfinfo pdffonts pdftotext sha256sum; do
  check_program "$cmd"
done

if command -v git >/dev/null 2>&1; then
  printf 'Build source commit: '
  git rev-parse HEAD 2>/dev/null || printf '%s\n' 'not a Git checkout'
fi

checks=(
  scripts/check_qc_runner_manifest.py
  scripts/check_sources.py
  scripts/check_tex_structure_52.py
  scripts/check_ch09_cut_contours.py
  scripts/check_ch02_math.py
  scripts/check_ch03_ch04_math.py
  scripts/check_ch05_strict_source_geometry.py
  scripts/check_exercise_math.py
  scripts/check_ch10_math.py
  scripts/check_ch10_contour_decay.py
  scripts/check_ch11_math.py
  scripts/check_ch11_power_series_boundary.py
  scripts/check_qc_ledger.py
  scripts/check_second_pass_math.py
  scripts/check_ch07_figure_geometry.py
  scripts/check_backmatter.py
  scripts/check_frontmatter_ch01.py
  scripts/check_ch02_body_math.py
  scripts/check_ch03_ch05_final_audit.py
  scripts/check_ch06_core_contours.py
  scripts/check_ch06_paths_star_geometry.py
  scripts/check_ch07_diagram_geometry.py
  scripts/check_ch07_cauchy_examples.py
  scripts/check_ch08_taylor_zeros.py
  scripts/check_ch09_residues.py
  scripts/check_ch09_exercise_supplement_01_15.py
  scripts/check_ch10_trigonometric_geometry.py
  scripts/check_ch10_exercise_supplement_01_09.py
  scripts/check_ch10_exercise_supplement_10_18.py
  scripts/check_ch10_semicircle_figures.py
  scripts/check_ch10_ch11_crosschapter.py
)
for check in "${checks[@]}"; do
  echo "=== Mathematical/source audit: $check ==="
  python3 "$check"
done

echo '=== Full Chinese book XeLaTeX (latexmk runs necessary passes) ==='
latexmk -pdfxe -interaction=nonstopmode -halt-on-error -file-line-error main.tex

echo '=== A4/embedded-font and full-PDF preflight ==='
pdfinfo main.pdf | grep -E '^Pages:|^Page size:'
pdffonts main.pdf
python3 scripts/check_pdf_preflight.py main.pdf --require-chinese-index

echo '=== Reproducibility identity ==='
sha256sum main.pdf
echo 'PASS local full-book build + source/math + PDF checks.'
echo 'Human visual layout and mathematical peer review remain separate.'
