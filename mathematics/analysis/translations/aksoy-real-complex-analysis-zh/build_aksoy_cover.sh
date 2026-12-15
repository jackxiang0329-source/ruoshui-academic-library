#!/usr/bin/env bash
# One-page 170 x 240 mm all-vector title-page proof; not the whole book.
set -Eeuo pipefail
cd "$(dirname "$0")"
command -v xelatex >/dev/null || { echo "xelatex required" >&2; exit 127; }
command -v pdfinfo >/dev/null || { echo "pdfinfo required" >&2; exit 127; }
mkdir -p build/cover
for pass in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
    -output-directory=build/cover aksoy_cover_preview.tex \
    > "build/cover/pass$pass.stdout.log" 2>&1
done
pdf=build/cover/aksoy_cover_preview.pdf
test -s "$pdf"
pages="$(pdfinfo "$pdf" | awk '/^Pages:/{print $2}')"
test "$pages" = 1 || { echo "cover must be one PDF page: got $pages" >&2; exit 1; }
# TeX points expected for 170 x 240 mm, with a 0.2 pt tolerance.
pdfinfo "$pdf" | awk '
  /^Page size:/ {
    w=$3; h=$5;
    if (w<481.69 || w>482.09 || h<680.11 || h>680.51) {
      print "wrong cover trim size: " $0 > "/dev/stderr"; exit 1
    }
    found=1
  }
  END {if(!found) exit 1}
'
if grep -En 'Missing character:|Overfull \\hbox|Overfull \\vbox|LaTeX Warning:.*undefined' \
  build/cover/pass2.stdout.log; then
  echo "cover has missing glyphs, overfull boxes, or unresolved references" >&2
  exit 1
fi
if command -v pdffonts >/dev/null; then
  pdffonts "$pdf" > build/cover/fonts.txt
fi
if command -v pdftoppm >/dev/null; then
  pdftoppm -f 1 -singlefile -scale-to 1400 -png "$pdf" build/cover/cover-proof >/dev/null 2>&1
fi
echo "COVER PROOF PASSED: $pdf (1 page, 170 x 240 mm)"
