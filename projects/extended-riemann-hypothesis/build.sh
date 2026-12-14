#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build-diagnostics
for font in 'Liberation Serif' 'Liberation Sans' 'Noto Serif CJK SC' 'Noto Sans CJK SC' 'AR PL KaitiM GB'; do
  fc-match -f '%{family}\n' "$font" | grep -F "$font" >/dev/null || { echo "Missing font: $font" >&2; exit 1; }
done
for round in 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 56; do
  python3 "audit_round_$round.py" | tee "build-diagnostics/audit-$round.log"
done
for target in main audit-supplement; do
  for pass in 1 2 3 4; do
    xelatex -halt-on-error -interaction=nonstopmode -file-line-error "$target.tex" >"build-diagnostics/$target-latex-$pass.log" 2>&1
    if (( pass >= 3 )) && ! grep -Eiq 'Rerun to get|Label\(s\) may have changed|rerunfilecheck Warning: File.*has changed' "$target.log"; then break; fi
  done
  if grep -En 'Overfull|Underfull|Missing character|undefined references|Rerun to get|Label\(s\) may have changed|rerunfilecheck Warning: File.*has changed' "$target.log"; then
    echo "Final TeX log contains unresolved layout or reference warnings: $target" >&2; exit 1
  fi
  pdfinfo "$target.pdf" | tee "build-diagnostics/$target-pdfinfo.txt"
  pdftoppm -f 1 -l 1 -r 100 -png "$target.pdf" "build-diagnostics/$target-cover"
  pages=$(pdfinfo "$target.pdf" | awk '/^Pages:/{print $2}')
  pdftoppm -f "$pages" -l "$pages" -r 100 -png "$target.pdf" "build-diagnostics/$target-last"
done
pdftotext -f 1 -l 1 main.pdf - | grep -F 'The Extended Riemann Hypothesis' >/dev/null
pdftotext -f 3 -l 3 main.pdf - | grep -F '第一讲' >/dev/null
pdftotext audit-supplement.pdf build-diagnostics/audit-supplement.txt
grep -F '探针差商与联合饱和审计' build-diagnostics/audit-supplement.txt >/dev/null
sha256sum main.tex audit_collection.tex audit-supplement.tex audit_round_{39,40,41,42,43,44,45,46,47,48,49,50,51,52,53}.tex audit_round_{39,40,41,42,43,44,45,46,47,48,49,50,51,52,53}.py audit_round_56.py main.pdf audit-supplement.pdf | tee build-diagnostics/sha256.txt
