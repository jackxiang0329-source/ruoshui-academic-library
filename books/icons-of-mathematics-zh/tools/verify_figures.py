#!/usr/bin/env python3
"""Fail a release build when referenced original diagrams are absent or invalid."""
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = sorted((ROOT / "chapters").glob("ch*.tex"))
SOLUTIONS = sorted((ROOT / "solutions").glob("sol*.tex"))
EXPECTED = [f"1.{n}" for n in range(1,25)]
EXPECTED += [f"2.{n}" for n in range(1,8)]
EXPECTED += [f"3.{n}" for n in range(1,10)]
EXPECTED += [f"4.{n}" for n in range(1,24)]
EXPECTED += [f"5.{n}" for n in range(1,29)]
EXPECTED += [f"6.{n}" for n in range(1,21)]
EXPECTED += [f"7.{n}" for n in range(1,18)]
EXPECTED += [f"8.{n}" for n in range(1,17)]
EXPECTED += [f"9.{n}" for n in range(1,23)]
EXPECTED += [f"10.{n}" for n in range(1,23)]
EXPECTED += [f"11.{n}" for n in range(1,35)]
EXPECTED += [f"12.{n}" for n in range(1,20)]
EXPECTED += [f"13.{n}" for n in range(1,16)]
EXPECTED += [f"14.{n}" for n in range(1,15)]
EXPECTED += [f"15.{n}" for n in range(1,21)]
EXPECTED += [f"16.{n}" for n in range(1,35)]
EXPECTED += [f"17.{n}" for n in range(1,23)]
EXPECTED += [f"18.{n}" for n in range(1,17)]
EXPECTED += [f"19.{n}" for n in range(1,13)]
EXPECTED += [f"20.{n}" for n in range(1,14)]
EXPECTED += [f"S1.{n}" for n in range(1,3)]
EXPECTED += ["S2.1"]
EXPECTED += [f"S3.{n}" for n in range(1,9)]
EXPECTED += [f"S4.{n}" for n in range(1,7)]
EXPECTED += [f"S5.{n}" for n in range(1,6)]
EXPECTED += [f"S6.{n}" for n in range(1,9)]
EXPECTED += [f"S7.{n}" for n in range(1,9)]
EXPECTED += [f"S8.{n}" for n in range(1,7)]
EXPECTED += [f"S9.{n}" for n in range(1,3)]
EXPECTED += [f"S10.{n}" for n in range(1,6)]
EXPECTED += [f"S11.{n}" for n in range(1,8)]
EXPECTED += [f"S12.{n}" for n in range(1,6)]
EXPECTED += [f"S13.{n}" for n in range(1,4)]
EXPECTED += [f"S14.{n}" for n in range(1,6)]
EXPECTED += ["S15.1"]
EXPECTED += [f"S16.{n}" for n in range(1,11)]
EXPECTED += [f"S17.{n}" for n in range(1,3)]
EXPECTED += [f"S18.{n}" for n in range(1,5)]
EXPECTED += ["S19.1"]
EXPECTED += [f"S20.{n}" for n in range(1,6)]
refs = []
for path in CHAPTERS + SOLUTIONS:
    source = path.read_text(encoding="utf-8")
    refs.extend(re.findall(r"\\(?:figfromsource|solfigfromsource)\{((?:[1-9]\d*|S[1-9]\d*)\.\d+)\}", source))
if len(refs) != len(set(refs)):
    raise SystemExit("Duplicate figure references detected")
if sorted(refs) != sorted(EXPECTED):
    missing = sorted(set(EXPECTED) - set(refs))
    extra = sorted(set(refs) - set(EXPECTED))
    raise SystemExit(f"Unexpected figure references: missing={missing}, extra={extra}")
missing = []
bad = []
for ref in EXPECTED:
    path = ROOT / "figures" / f"fig-{ref}.png"
    if not path.is_file():
        missing.append(ref)
        continue
    with path.open("rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        bad.append(ref)
        continue
    width, height = struct.unpack(">II", header[16:24])
    if width < 150 or height < 40:
        bad.append(ref)
if missing or bad:
    print(f"Referenced figures: {len(EXPECTED)}, missing={len(missing)}, invalid={len(bad)}", file=sys.stderr)
    print(f"Missing IDs: {missing}", file=sys.stderr)
    print(f"Invalid IDs: {bad}", file=sys.stderr)
    print("Please populate the private project's figures/ folder from the original-PDF extracts.", file=sys.stderr)
    raise SystemExit(1)
print(f"Figure preflight OK: {len(EXPECTED)} sourced PNG figures")
