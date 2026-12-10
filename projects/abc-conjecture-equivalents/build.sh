#!/usr/bin/env bash
# 从任意目录运行；真实编译、诊断及PDF检查，不以静态检查代替编译。
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
mkdir -p build-diagnostics
mode="${1:-all}"
case "$mode" in all|--compile-only) ;; *) echo "用法: bash build.sh [--compile-only]" >&2; exit 2 ;; esac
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
if [[ "$mode" == all ]]; then
  echo "=== 源码及依赖审计 ==="
  bash audit.sh
else
  echo "=== 独立编译：数学审计由另一任务执行 ==="
fi
echo "=== XeLaTeX / Biber ==="
rm -f main.pdf main.bbl main.blg main.log
latexmk -gg -xelatex -bibtex -interaction=nonstopmode -halt-on-error -file-line-error -recorder main.tex
test -s main.pdf
test -s main.bbl
test -s main.blg
python3 - <<'PY'
from pathlib import Path
import re
expected = set(re.findall(r"^@\w+\{([^,]+),", Path("references.bib").read_text(encoding="utf-8"), re.M))
actual = set(re.findall(r"\\entry\{([^}]+)\}", Path("main.bbl").read_text(encoding="utf-8")))
assert expected == actual, {"missing": sorted(expected-actual), "extra": sorted(actual-expected)}
print(f"书目后端实际生成 {len(actual)} 项")
PY
if grep -nE '\b(WARN|ERROR)[[:space:]]+-' main.blg; then
  echo "Biber 存在警告或错误，需核查书目"
  exit 1
fi
echo "=== PDF 元数据与字体 ==="
pdfinfo main.pdf | tee build-diagnostics/pdfinfo.txt
pdffonts main.pdf | tee build-diagnostics/pdffonts.txt
pdftotext -layout main.pdf build-diagnostics/text.txt
grep -q '三千弱水杂谈' build-diagnostics/text.txt
grep -q '参考文献' build-diagnostics/text.txt
grep -q 'ABC' build-diagnostics/text.txt
# 保存警告；最后一次XeLaTeX运行的未定义引用或缺字为硬性阻塞。
grep -nE 'Overfull|Underfull|Warning|Missing character' main.log > build-diagnostics/tex-warnings.txt || true
if grep -nE 'There were undefined references|Citation .* undefined|Reference .* undefined|Missing character:|Please \(re\)run Biber' main.log; then
  echo "最终编译仍存在未定义引用或缺字"
  exit 1
fi
sha256sum main.tex references.bib ../../templates/elegantbook/elegantbook.cls main.pdf > build-diagnostics/sha256.txt
echo "BUILD PASSED: 实际PDF已生成；仍须人工逐页视觉检查。"
