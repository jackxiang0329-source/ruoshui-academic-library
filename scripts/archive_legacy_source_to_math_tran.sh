#!/usr/bin/env bash
# Preserve EVERY tracked source file, binary and commit from the old private
# repository in namespaced archival branches/tags of the new private repository.
# Requires git credentials with read access to source and write access to target.
# Works in Git Bash or Linux/GitHub Codespaces. DOES NOT DELETE either repository.
set -euo pipefail

SOURCE_URL="https://github.com/jackxiang0329-source/math-book-translations.git"
TARGET_URL="https://github.com/jackxiang0329-source/math_tran.git"
SOURCE_EXPECTED_MAIN="29622c68b3ad863a770ca1708da4d4cf383732af"
ARCHIVE_BRANCH_PREFIX="archive/math-book-translations"
ARCHIVE_TAG_PREFIX="legacy-math-book-translations"
EXPECTED_FILES=720
EXPECTED_BINARY_OBJECTS=19

command -v git >/dev/null || { echo 'ERROR: git not installed' >&2; exit 1; }
command -v mktemp >/dev/null || { echo 'ERROR: mktemp not available' >&2; exit 1; }
command -v awk >/dev/null || { echo 'ERROR: awk not available' >&2; exit 1; }

tmp_dir="$(mktemp -d)"
trap 'rm -rf -- "$tmp_dir"' EXIT
mirror="$tmp_dir/legacy.git"
echo '[1/6] Clone old private repository and all branches/tags (temporary bare mirror)'
git clone --mirror "$SOURCE_URL" "$mirror"
old_main="$(git --git-dir="$mirror" rev-parse --verify refs/heads/main)"
if [[ "$old_main" != "$SOURCE_EXPECTED_MAIN" ]]; then
  echo "BLOCKED: source main changed ($old_main); refresh inventory and check changes before archiving." >&2
  exit 1
fi

echo '[2/6] Verify complete tracked snapshot (720 files, including root files)'
file_count="$(git --git-dir="$mirror" ls-tree -r --name-only refs/heads/main | wc -l | tr -d ' ')"
if [[ "$file_count" != "$EXPECTED_FILES" ]]; then
  echo "BLOCKED: expected $EXPECTED_FILES files, got $file_count" >&2
  exit 1
fi

echo '[3/6] Verify each of 17 PDFs, one ZIP and one independent Git bundle'
validated=0
while IFS='|' read -r expected_sha expected_bytes path; do
  [[ -z "$expected_sha" ]] && continue
  actual_sha="$(git --git-dir="$mirror" rev-parse "refs/heads/main:$path")"
  actual_bytes="$(git --git-dir="$mirror" cat-file -s "$actual_sha")"
  if [[ "$actual_sha" != "$expected_sha" || "$actual_bytes" != "$expected_bytes" ]]; then
    echo "BLOCKED: SHA/size mismatch: $path" >&2
    exit 1
  fi
  git --git-dir="$mirror" cat-file -e "$actual_sha^{blob}"
  validated=$((validated + 1))
done <<'BINARY_MANIFEST'
3eaeccd64ee75e171cb97b4ea8d5afddafbac788|3030444|图书翻译/zorich/Mathematical Analysis I (Vladimir A. Zorich) .pdf
d349c799ab493ba751c4fce94de5144571e302cf|6253327|图书翻译/zorich/Mathematical Analysis II (Vladimir A. Zorich) .pdf
34e71465fee8c60558e84abd15fd611080cd58e8|1204418|图书翻译/zorich/zorich_solutions.pdf
a7b42011159f297b721e5c95e409aa6dad86bd31|1247752|图书翻译/哥德巴赫猜想：选论/哥德巴赫猜想：选论.pdf
02b491e77e8f08035f7457022b1d30db0a53b9e4|1347637|图书翻译/数学分析中的极限级数和连分数积分/数学分析中的极限级数和连分数积分.pdf
bb8da211129d924fbccfd94c48327ad1fb35832c|1690904|图书翻译/数学分析中的极限级数和连分数积分/数学分析里面的极限级数和连分数积分（英文版）.pdf
05ef1c814b1bf6676db518fe53bfdd28b9796689|3340653|图书翻译/数学分析中的问题与定理【波利亚】/合订本/数学分析中的问题与定理（合订本）.pdf
7264bd751dc47f7fda7c4c7cb529002c6c7e491a|2144917|图书翻译/数学分析中的问题与定理【波利亚】/第一册/数学分析中的问题与定理（第一卷）.pdf
0b6a4e762d50273ba87b17d4570fd657f84a9f2b|2004798|图书翻译/数学分析中的问题与定理【波利亚】/第二册/数学分析中的问题与定理（第二卷）.pdf
3662324f2b0e761bdfe0fb0128c43c64e9838932|1648706|图书翻译/数学分析习题集【Piotr Biler】/数学分析习题集【Piotr Biler】.pdf
69591d197ed4ff40cc16b6d1f6daef0fcae25136|1819407|图书翻译/数学分析原理【Rudin】/rudin_en.pdf
e51903fcafabaa37be127a4daecd7ed25ac77fb2|3687084|图书翻译/数学分析原理【Rudin】/归档压缩包/数学分析原理【Rudin】.zip
cbfaae82ae26a1dc4761eebc2dfdb257bfa94498|1800108|图书翻译/数学分析原理【Rudin】/数学分析原理.pdf
3a2c5e296d00db8bec82ae725040e50a8ee53b69|3188316|图书翻译/数论中未解决的问题/数论中未解决的问题.pdf
5336eb5b34bf09329b5d953c024ae71af11b14d7|2367234|图书翻译/未解决的数学问题/未解决的数学问题.pdf
0667ea4da798d4e199dcfdd9c34eab28dacd025d|2552053|图书翻译/未解决的数论及几何问题/未解决的数论及几何问题.pdf
6b7a8d8e0a8529da47570896a156affb9bf40e3a|1789355|图书翻译/精进数学分析能力【Ovidiu Furdui】/精进数学分析能力.pdf
79af1120e9bdce4e5e47dc1440d88757741650e8|1346815|图书翻译/贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）/Berkovich.pdf
4b31fe4440baa6f43e6c881fff2c16d3735617de|418700|_history/贝尔科维奇_俄语翻译.bundle
BINARY_MANIFEST
if [[ "$validated" != "$EXPECTED_BINARY_OBJECTS" ]]; then
  echo "BLOCKED: expected $EXPECTED_BINARY_OBJECTS important binary objects, checked $validated" >&2
  exit 1
fi

echo '[4/6] Push ALL source Git branches into namespaced target archive branches'
# No force, no target main changes. Git transfers ALL reachable objects and history,
# unlike the connector API, which cannot retrieve binary blob content.
git --git-dir="$mirror" push "$TARGET_URL" \
  "refs/heads/*:refs/heads/$ARCHIVE_BRANCH_PREFIX/*"

echo '[5/6] Preserve source tags, if any, under namespaced tags'
if [[ -n "$(git --git-dir="$mirror" for-each-ref --format='%(refname)' refs/tags)" ]]; then
  git --git-dir="$mirror" push "$TARGET_URL" \
    "refs/tags/*:refs/tags/$ARCHIVE_TAG_PREFIX/*"
fi

echo '[6/6] Verify every original branch points to the same commit on target'
branch_count=0
while IFS= read -r branch; do
  [[ -z "$branch" ]] && continue
  local_sha="$(git --git-dir="$mirror" rev-parse "refs/heads/$branch")"
  remote_sha="$(git ls-remote "$TARGET_URL" "refs/heads/$ARCHIVE_BRANCH_PREFIX/$branch" | awk 'NR==1 {print $1}')"
  if [[ "$remote_sha" != "$local_sha" ]]; then
    echo "BLOCKED: archive ref mismatch: $branch ($local_sha vs $remote_sha)" >&2
    exit 1
  fi
  echo "Verified: archive/$branch -> $remote_sha"
  branch_count=$((branch_count + 1))
done < <(git --git-dir="$mirror" for-each-ref --format='%(refname:strip=2)' refs/heads)
if [[ "$branch_count" -lt 2 ]]; then
  echo "BLOCKED: expected main and historical backup branch, found $branch_count" >&2
  exit 1
fi

echo 'SUCCESS: all old branches, history and 720 tracked files including all 19 binaries archived.'
echo 'Inspect these target refs before deleting the source repository:'
echo '  https://github.com/jackxiang0329-source/math_tran/tree/archive/math-book-translations/main'
echo '  https://github.com/jackxiang0329-source/math_tran/tree/archive/math-book-translations/backup/pre-classification-2026-10-24'
echo 'The 14 normalized books remain separately gated in Draft PR #40.'
