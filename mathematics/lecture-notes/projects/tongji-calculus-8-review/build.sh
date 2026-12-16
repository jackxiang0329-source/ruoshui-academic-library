#!/usr/bin/env bash
# Build in an isolated directory; replace published files only after verification.
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
for cmd in xelatex biber xdvipdfmx pdfinfo pdftotext; do command -v "$cmd" >/dev/null || { echo "Missing $cmd" >&2; exit 1; }; done
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
# Resolve shared template symlinks before entering the isolated work directory.
cp -L "$root"/{gaoshu_notes.tex,elegantbook.cls,elegantbook-local.cls,math-cover.png} "$work/"
cp -r "$root"/{topics,advanced,deep,sections} "$work/"
cd "$work"
xelatex -no-pdf -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
biber gaoshu_notes
xelatex -no-pdf -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
cp gaoshu_notes.toc previous.toc
cp gaoshu_notes.out previous.out
xelatex -no-pdf -interaction=nonstopmode -halt-on-error gaoshu_notes.tex
cmp previous.toc gaoshu_notes.toc
cmp previous.out gaoshu_notes.out
xdvipdfmx -q -o gaoshu_notes.pdf gaoshu_notes.xdv
pdfinfo gaoshu_notes.pdf
pdftotext gaoshu_notes.pdf /dev/null
cp gaoshu_notes.pdf "$root/.gaoshu_notes.pdf.tmp"
cp gaoshu_notes.log "$root/.BUILD.log.tmp"
mv "$root/.gaoshu_notes.pdf.tmp" "$root/gaoshu_notes.pdf"
mv "$root/.BUILD.log.tmp" "$root/BUILD.log"
