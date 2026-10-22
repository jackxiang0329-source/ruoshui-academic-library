#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
shopt -s nullglob
parts=(figure-assets/figures.tar.gz.part*)
if (( ${#parts[@]} != 17 )); then
  echo "Expected 17 original illustration archive segments; found ${#parts[@]}" >&2
  exit 1
fi
actual=$(cat "${parts[@]}" | sha256sum | cut -d' ' -f1)
expected=0329d9e076cca26e56a270eb033c9a3f63e22ebc3b35432b1bb8757dc3d9cb18
if [[ "$actual" != "$expected" ]]; then
  echo "Figure archive checksum mismatch: $actual" >&2
  exit 1
fi
cat "${parts[@]}" | tar -xz -C .
count=$(find figures -maxdepth 1 -type f -name '*.pdf' | wc -l)
if [[ "$count" -ne 250 ]]; then
  echo "Expected 250 extracted vector illustrations; found $count" >&2
  exit 1
fi
python3 validate_sources.py
python3 validate_part1_figures.py
python3 validate_parts2_3_figures.py
python3 validate_bibliography_index.py
python3 validate_final_book.py
python3 validate_terminology.py
python3 validate_strict_final_crosscheck.py
python3 validate_strict_math_1_4.py
python3 validate_strict_math_5_8.py
python3 validate_strict_math_9_12.py
python3 validate_strict_math_13_16.py
python3 validate_strict_math_17_20.py
python3 validate_hexominoes.py
echo "Restored 250 vector illustrations; source, catalog and hexomino checks passed."
