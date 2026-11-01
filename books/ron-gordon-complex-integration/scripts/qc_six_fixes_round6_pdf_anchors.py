#!/usr/bin/env python3
"""Regression for the real Poppler -dests format and mixed amsmath anchors.

Run from the book directory: python3 scripts/qc_six_fixes_round6_pdf_anchors.py
This uses sample Poppler output, not a substitute for full-book PDF preflight.
"""
from pathlib import Path
from check_pdf_preflight import (
    math_anchor_failures, math_destinations, source_math_counts,
)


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


# A full synthetic book with exactly the same 949 tagged displays as the
# actual translation showed 949 AMS anchors and 763 equation anchors.
# With the equation-counter hook removed, Poppler still reports all 949
# AMS targets, but only six equation targets.  The old combined >=900 test
# *incorrectly passed* this broken PDF; the source-aware gate must reject it.
healthy = (
    {f"AMS.{n}" for n in range(1, 950)}
    | {f"equation.{chapter}.{n}" for chapter in range(1, 7)
       for n in range(1, 128)}
    | {"equation.6.128"}
)
assert len([x for x in healthy if x.startswith("equation.")]) == 763
assert not math_anchor_failures(healthy, 949, 763)
collapsed_but_numerous = (
    {f"AMS.{n}" for n in range(1, 950)}
    | {f"equation.{chapter}.1" for chapter in range(1, 7)}
)
assert len(collapsed_but_numerous) == 955  # old test would accept this!
failures = math_anchor_failures(collapsed_but_numerous, 949, 763)
assert len(failures) == 1 and "collapsed equation" in failures[0], failures
assert math_anchor_failures({f"equation.1.{n}" for n in range(1, 951)}, 949, 763)

# When running in the complete repository, verify the counter is grounded
# in the chapter source files rather than a fabricated expected count.
root = Path(__file__).resolve().parents[1]
if (root / "chapters").is_dir():
    actual_tags, actual_equations = source_math_counts(root / "chapters")
    assert actual_tags == 949, actual_tags
    assert actual_equations > 6, actual_equations

print("PASS QC6: real-format AMS/equation destination parsing, source-aware anti-collapse gate")
