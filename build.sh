#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
mkdir -p "$root/build"
summary="$root/build/summary.txt"
: > "$summary"
fail() { printf '%s\n' "$*" | tee -a "$summary" >&2; exit 1; }
shopt -s nullglob
books=(01-教材/[0-9][0-9]-*/ 02-教辅/[0-9][0-9]-*/ 03-习题集/[0-9][0-9]-*/)
if (($#)); then books=("$@"); fi
if ((${#books[@]} == 0)); then fail '未发现书稿'; fi
for book in "${books[@]}"; do
  book="${book%/}"
  for f in main.tex part01.tex part02.tex; do
    [[ -f "$book/$f" ]] || fail "正文尚未完整导入：$book/$f"
  done
done
mkdir -p "$root/build/template"
if ! python3 - "$root/build/template/elegantbook.cls" <<'PY' 2>&1 | tee -a "$summary"
import urllib.request, json, base64, hashlib, pathlib, sys, os
p=pathlib.Path(sys.argv[1]);sha='ad8bb9ce1d0669c8846cc90708901b823aedb72e'
def gitsha(data): return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
if not p.exists() or gitsha(p.read_bytes()) != sha:
    url=f'https://api.github.com/repos/ElegantLaTeX/ElegantBook/git/blobs/{sha}'
    headers={'Accept':'application/vnd.github+json','User-Agent':'Probability-Statistics-LaTeX-Build'}
    if os.environ.get('GITHUB_TOKEN'): headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=60) as response:
        data=base64.b64decode(json.load(response)['content'])
    if gitsha(data)!=sha: raise RuntimeError('ElegantBook Git blob hash mismatch')
    p.write_bytes(data)
print('Official ElegantBook Git blob verified:',sha)
PY
then
  fail '正式模板获取或校验失败；未开始书稿编译。'
fi
export TEXINPUTS="$root/build/template//:${TEXINPUTS:-}:"
failed=()
passed=()
for book in "${books[@]}"; do
  book="${book%/}"
  dest="$root/build/$book"; mkdir -p "$dest"
  rm -f "$dest/main.pdf" "$dest/run1.txt" "$dest/run2.txt"
  if (
    set -e
    cd "$book"
    for run in 1 2; do
      if ! xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory="$dest" main.tex >"$dest/run${run}.txt" 2>&1; then
        tail -n 40 "$dest/run${run}.txt" >&2
        exit 1
      fi
    done
    if grep -q 'ELEGANTBOOK NOT INSTALLED - FALLBACK VALIDATION' "$dest/main.log"; then
      echo '正式模板未加载，拒绝将备用编译标记为正式成果。' >&2; exit 1
    fi
    [[ -s "$dest/main.pdf" && -s "$dest/main.log" ]] || exit 1
  ); then
    passed+=("$book")
  else
    failed+=("$book")
    rm -f "$dest/main.pdf"
    printf '编译失败：%s；日志 %s/run1.txt 或 run2.txt\n' "$book" "$dest" | tee -a "$summary" >&2
  fi
done
printf "成功：%s 册；失败：%s 册\n" "${#passed[@]}" "${#failed[@]}" | tee -a "$summary"
if ((${#failed[@]})); then
  printf "%s\n" "${failed[@]}" | tee -a "$summary" >&2
  exit 1
fi
