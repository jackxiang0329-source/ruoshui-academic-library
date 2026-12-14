#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build-diagnostics
for font in 'Liberation Serif' 'Liberation Sans' 'Noto Serif CJK SC' 'Noto Sans CJK SC' 'AR PL KaitiM GB'; do
  fc-match -f '%{family}\n' "$font" | grep -F "$font" >/dev/null || { echo "Missing font: $font" >&2; exit 1; }
done
for round in 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53; do
  python3 "audit_round_$round.py" | tee "build-diagnostics/audit-$round.log"
done
for pass in 1 2 3 4; do
  xelatex -halt-on-error -interaction=nonstopmode -file-line-error main.tex >"build-diagnostics/latex-$pass.log" 2>&1
  if (( pass >= 2 )) && ! grep -Eiq 'Rerun to get|Label\(s\) may have changed|rerunfilecheck Warning: File.*has changed' main.log; then break; fi
done
if grep -En 'Overfull|Underfull|Missing character|undefined references|Rerun to get|Label\(s\) may have changed|rerunfilecheck Warning: File.*has changed' main.log; then
  echo "Final TeX log contains unresolved layout or reference warnings" >&2; exit 1
fi
pdfinfo main.pdf | tee build-diagnostics/pdfinfo.txt
pdftoppm -f 1 -l 1 -r 100 -png main.pdf build-diagnostics/cover
pages=$(pdfinfo main.pdf | awk '/^Pages:/{print $2}')
pdftoppm -f "$pages" -l "$pages" -r 100 -png main.pdf build-diagnostics/last
sha256sum main.tex audit_round_{39,40,41,42,43,44,45,46,47,48,49,50,51,52,53}.tex audit_round_{39,40,41,42,43,44,45,46,47,48,49,50,51,52,53}.py main.pdf | tee build-diagnostics/sha256.txt
