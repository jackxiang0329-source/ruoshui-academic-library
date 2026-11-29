#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
shopt -s nullglob
books=(01-教材/[0-9][0-9]-*/ 02-教辅/[0-9][0-9]-*/ 03-习题集/[0-9][0-9]-*/)
if ((${#books[@]} == 0)); then echo "未发现书稿" >&2; exit 1; fi
if (($#)); then
  books=("$@")
fi
for book in "${books[@]}"; do
  book="${book%/}"
  for f in main.tex part01.tex part02.tex; do
    if [[ ! -f "$book/$f" ]]; then
      echo "正文尚未完整导入：$book/$f" >&2
      exit 1
    fi
  done
done
mkdir -p "$root/build/template"
python3 - "$root/build/template/elegantbook.cls" <<'PY'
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
export TEXINPUTS="$root/build/template//:${TEXINPUTS:-}:"
failed=()
passed=()
for book in "${books[@]}"; do
  book="${book%/}"
  dest="$root/build/$book"; mkdir -p "$dest"
  if (
    set -e
    cd "$book"
    for run in 1 2; do
      xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory="$dest" main.tex >"$dest/run${run}.txt" 2>&1 || exit 1
    done
    if grep -q 'ELEGANTBOOK NOT INSTALLED - FALLBACK VALIDATION' "$dest/main.log"; then
      echo '正式模板未加载，拒绝将备用编译标记为正式成果。' >&2; exit 1
    fi
  ); then
    passed+=("$book")
  else
    failed+=("$book")
    echo "编译失败：$book；日志 $dest/run1.txt 或 run2.txt" >&2
  fi
done
printf "成功：%s 册；失败：%s 册\n" "${#passed[@]}" "${#failed[@]}" | tee "$root/build/summary.txt"
if ((${#failed[@]})); then
  printf "%s\n" "${failed[@]}" | tee -a "$root/build/summary.txt" >&2
  exit 1
fi
