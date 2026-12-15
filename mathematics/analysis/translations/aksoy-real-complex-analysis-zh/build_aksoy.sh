#!/usr/bin/env bash
# Reproducible local three-pass XeLaTeX build of the cumulative Chinese edition.
# Run: bash "图书翻译/实分析与复分析基础【Aksoy】/build_aksoy.sh"
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
mkdir -p build

# Stage M-12: full recursive source graph check before expensive compilation.
# Node is optional for older local machines; GitHub Actions always runs this gate.
command -v node >/dev/null 2>&1 || { echo "ERROR: Node.js required for publication gates" >&2; exit 127; }
node qa/scripts/qa_aksoy_consolidation.js | tee build/tex-consolidation-audit.json
node qa/scripts/qa_aksoy_problem330_bundle.js | tee build/problem330-blob-audit.log
node qa/scripts/qa_post8_build_gate12.js | tee build/gate12-preflight.json
node qa/scripts/qa_publication_gate13.js --strict | tee build/gate13-publication-audit.json
node qa/scripts/qa_terminology_publication.js --strict | tee build/terminology-publication-audit.json

command -v xelatex >/dev/null || { echo "ERROR: xelatex is not installed" >&2; exit 127; }
command -v python3 >/dev/null || { echo "ERROR: python3 is not installed" >&2; exit 127; }

# Verify all source inputs really exist before an expensive TeX build.
python3 - <<'PY'
from pathlib import Path
import re
root = Path("aksoy_main.tex").read_text(encoding="utf-8")
includes = re.findall(r"\\input\{([^}]+)\}", root)
missing = [name for name in includes if not Path(name).is_file()]
if missing:
    raise SystemExit("MISSING INPUTS:\n" + "\n".join(missing))
if len(includes) != len(set(includes)):
    raise SystemExit("ERROR: duplicate module inputs detected")
print(f"Preflight OK: {len(includes)} unique module inputs found")
PY

# Distinct passes make cross-reference problems reproducible.
for n in 1 2 3; do
  echo "========== XeLaTeX pass ${n}/3 =========="
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
    -output-directory=build aksoy_main.tex \
    >"build/pass-${n}.stdout.log" 2>&1 || {
      echo "XeLaTeX pass ${n} FAILED. Last 60 log lines:" >&2
      tail -n 60 "build/pass-${n}.stdout.log" >&2
      exit 1
    }
done

test -s build/aksoy_main.pdf || { echo "ERROR: PDF missing or empty" >&2; exit 1; }
python3 qa/scripts/qa_pdf_publication.py build/aksoy_main.pdf | tee build/pdf-publication-audit.json
echo "========== PDF verification =========="
if command -v pdfinfo >/dev/null; then
  pdfinfo build/aksoy_main.pdf | grep -E '^(Pages|Page size|File size):'
fi
grep -nE 'Overfull \\hbox|Overfull \\vbox|Underfull \\hbox|Undefined control sequence|LaTeX Warning' \
  build/pass-3.stdout.log > build/layout-warnings.txt || true
echo "Nonfatal layout-warning report: build/layout-warnings.txt"
# Print acceptance gate: fail on objectively broken output, but leave underfull lines for manual review.
if grep -nE 'Missing character:|Overfull \\hbox|Overfull \\vbox|LaTeX Warning: (There were undefined references|Reference .* undefined|Citation .* undefined|Label\(s\) may have changed)' build/pass-3.stdout.log; then
  echo "ERROR: blocking typography, glyph or reference warnings remain after pass 3" >&2
  exit 1
fi
echo "PDF: build/aksoy_main.pdf"
echo "SUCCESS: independent XeLaTeX passes 1, 2, and 3 completed."
