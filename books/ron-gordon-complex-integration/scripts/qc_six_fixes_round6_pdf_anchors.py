#!/usr/bin/env python3
"""Regression for the real Poppler -dests format and mixed amsmath anchors.

Run from the book directory: python3 scripts/qc_six_fixes_round6_pdf_anchors.py
This uses sample Poppler output, not a substitute for full-book PDF preflight.
"""
from check_pdf_preflight import math_destinations


def line(page: int, name: str) -> str:
    return f'{page:4d} [ XYZ  200  500 null      ] "{name}"'


sample = "\n".join((
    "Page  Destination                 Name",
    line(1, "AMS.1"),
    line(1, "AMS.2"),
    line(1, "AMS.4"),
    line(1, "Doc-Start"),
    line(1, "equation.0.2"),
    line(1, "equation.0.3"),
    line(1, "page.1"),
))
assert math_destinations(sample) == {
    "AMS.1", "AMS.2", "AMS.4", "equation.0.2", "equation.0.3"
}

# A collapsed PDF with only one anchor per chapter must never pass.
collapsed = "\n".join(line(1, f"equation.{chapter}.1") for chapter in range(1, 7))
assert len(math_destinations(collapsed)) == 6
assert len(math_destinations(collapsed)) < 900

# Mixed tagged equation/align displays must not be rejected merely because
# some of their destinations are in the AMS rather than equation namespace.
mixed = "\n".join(
    [line(1, f"equation.1.{n}") for n in range(1, 701)]
    + [line(2, f"AMS.{n}") for n in range(1, 251)]
)
assert len(math_destinations(mixed)) == 950
assert len(math_destinations(mixed)) >= 900
assert "page.1" not in math_destinations(sample)

print("PASS QC6: real-format AMS/equation destination parsing, missing-anchor rejection")
