#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
export TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}"
evidence=build-evidence.txt
: > "$evidence"
stage=初始化
trap 'rc=$?; printf "失败：阶段=%s，状态=%s，行=%s\n" "$stage" "$rc" "$LINENO" | tee -a "$evidence" >&2; exit "$rc"' ERR
run_stage() {
  stage=$1
  shift
  printf '\n=== %s ===\n' "$stage" | tee -a "$evidence"
  "$@" 2>&1 | tee -a "$evidence"
}
check_biber() {
  if grep -nE '\b(WARN|ERROR)[[:space:]]+-' main.blg; then
    return 1
  else
    local rc=$?
    [[ "$rc" == 1 ]]
  fi
}
printf '源码版本：%s\n' "$(git rev-parse HEAD 2>/dev/null || printf '未知')" | tee -a "$evidence"
run_stage 模板预检 test -s ../../templates/elegantbook/elegantbook.cls
run_stage XeLaTeX版本 xelatex --version
run_stage Biber版本 biber --version
for font in FandolSong-Regular.otf FandolHei-Regular.otf FandolHei-Bold.otf FandolKai-Regular.otf FandolFang-Regular.otf; do
  run_stage "字体预检：$font" kpsewhich "$font"
done
if [[ "${CHEN_SKIP_AUDIT:-0}" != 1 ]]; then
  run_stage Python全量审计 python3 -u audit.py
  run_stage 数值证书与正文端点联检 node cert_verify.js
fi
run_stage 清除旧编译产物 rm -f -- main.pdf main.xdv main.log main.blg main.bbl release-evidence.json
run_stage 全书编译 latexmk -gg -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -recorder main.tex
for file in main.pdf main.bbl main.blg main.log; do
  run_stage "产物检查：$file" test -s "$file"
done
run_stage TeX日志检查 python3 audit.py --log main.log
run_stage Biber日志检查 check_biber
check_release() {
  python3 audit_release.py main references.bib | tee release-evidence.json
}
run_stage 出版产物联检 check_release
run_stage PDF信息 pdfinfo main.pdf
run_stage PDF字体 pdffonts main.pdf
printf '\n通过：本次全书构建及日志检查\n' | tee -a "$evidence"
