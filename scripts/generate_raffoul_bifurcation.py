#!/usr/bin/env python3
"""Deterministically regenerate or verify Raffoul 2025 original Figure 2.4.

Model x(n+1) = r*x(n)*(1-x(n)), starting x(1)=0.5.
This is numerical-source QA, not a proof of positive Lyapunov exponent.
Usage:
  python3 scripts/generate_raffoul_bifurcation.py --check   # no writes; CI
  python3 scripts/generate_raffoul_bifurcation.py --write   # regenerate tracked data
"""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "books/raffoul-difference-equations-applications-zh/figures/raffoul-figure-2-4.dat"
GRIDS = ((1.0, 3.0, 200, 1),
         (3.0, 3.45, 90, 2),
         (3.45, 3.57, 60, 8),
         (3.57, 3.999, 429, 40))
BURN_IN = 1300
EXPECTED_ROWS = 18021


def build():
    lines = ["r x"]
    for lo, hi, segments, keep in GRIDS:
        for index in range(segments + 1):
            if lo != 1.0 and index == 0:
                continue
            r = lo + (hi - lo) * index / segments
            x = 0.5
            for _ in range(BURN_IN):
                x = r*x*(1-x)
            for _ in range(keep):
                x = r*x*(1-x)
                assert 0.0 <= x <= 1.0
                lines.append(f"{r:.6f} {x:.6f}")
    assert len(lines)-1 == EXPECTED_ROWS
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--write", action="store_true")
    args = parser.parse_args()
    expected = build()
    # The exact r=4 orbit with x(1)=1/2 is 1, 0, 0, ...
    x = .5
    x = 4*x*(1-x)
    assert x == 1.0
    x = 4*x*(1-x)
    assert x == 0.0
    if args.write:
        TARGET.write_text(expected, encoding="utf-8")
        print("Wrote", EXPECTED_ROWS, "bifurcation samples to", TARGET)
    else:
        if not TARGET.exists():
            raise SystemExit(f"Missing tracked orbit data: {TARGET}")
        existing = TARGET.read_text(encoding="utf-8")
        if existing != expected:
            raise SystemExit("FAIL: Figure 2.4 data differ from deterministic generation")
        print("PASS: 18021 Figure 2.4 points, exact parameters/iteration reproducible")


if __name__ == "__main__":
    main()
