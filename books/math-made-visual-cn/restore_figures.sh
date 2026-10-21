#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
shopt -s nullglob
parts=(figure-assets/figures.tar.gz.part*)
if (( ${#parts[@]} != 17 )); then
  echo "Expected 17 original illustration archive segments; found ${#parts[@]}" >&2
  exit 1
fi
cat "${parts[@]}" | tar -xz -C .
count=$(find figures -maxdepth 1 -type f -name '*.pdf' | wc -l)
if [[ "$count" -ne 250 ]]; then
  echo "Expected 250 extracted vector illustrations; found $count" >&2
  exit 1
fi
echo "Restored 250 original vector illustrations."
