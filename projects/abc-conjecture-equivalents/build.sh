#!/usr/bin/env bash
# 从任意目录运行；真实编译、诊断及PDF检查，不以静态检查代替编译。
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
mkdir -p build-diagnostics
exec > >(tee build-diagnostics/build.log) 2>&1
trap 'code=$?; echo "BUILD FAILED: line $LINENO, status $code"; exit "$code"' ERR
export TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}"
echo "=== 构建环境 ==="
date -u
uname -a
for cmd in xelatex biber latexmk kpsewhich pdfinfo pdffonts pdftotext python3; do
  command -v "$cmd"
done
xelatex --version | sed -n '1,2p'
biber --version
latexmk -v
echo "=== 模板及字体预检 ==="
test -s ../../templates/elegantbook/elegantbook.cls
test -s main.tex
test -s references.bib
for item in elegantbook.cls ctex.sty fontspec.sty xeCJK.sty biblatex.sty tikz.sty titlesec.sty tocloft.sty tcolorbox.sty mathtools.sty newtxtext.sty adforn.sty bbding.sty TeXGyreTermesX-Regular.otf TeXGyreTermesX-Bold.otf FandolSong-Regular.otf FandolHei-Regular.otf FandolKai-Regular.otf FandolFang-Regular.otf; do
  kpsewhich "$item"
done
if command -v fc-match >/dev/null; then
  for family in 'Noto Serif CJK SC' 'Noto Sans CJK SC' 'Noto Sans Mono CJK SC' 'Liberation Sans'; do
    fc-match -f '%{family}: %{file} (face %{index})\n' "$family"
  done
fi
echo "=== 源码及依赖审计 ==="
python3 audit.py
python3 audit_dependencies.py
echo "=== XeLaTeX / Biber ==="
latexmk -gg -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -recorder main.tex
test -s main.pdf
test -s main.bbl
echo "=== PDF 元数据与字体 ==="
pdfinfo main.pdf | tee build-diagnostics/pdfinfo.txt
pdffonts main.pdf | tee build-diagnostics/pdffonts.txt
pdftotext -layout main.pdf build-diagnostics/text.txt
grep -q '三千弱水杂谈' build-diagnostics/text.txt
grep -q '参考文献' build-diagnostics/text.txt
grep -q 'ABC' build-diagnostics/text.txt
# 保存警告；最后一次XeLaTeX运行的未定义引用或缺字为硬性阻塞。
grep -nE 'Overfull|Underfull|Warning|Missing character' main.log > build-diagnostics/tex-warnings.txt || true
if grep -nE 'There were undefined references|Citation .* undefined|Reference .* undefined|Missing character: There is no' main.log; then
  echo "最终编译仍存在未定义引用或缺字"
  exit 1
fi
echo "BUILD PASSED: 实际PDF已生成；仍须人工逐页视觉检查。"
