#!/usr/bin/env python3
"""QC6 regression: same-page formula mislinks must never pass preflight.

A PDF link to the correct *page* can still target the wrong equation:
the Poppler page-only test cannot detect this case. This negative test
asserts matching actual AMS named destinations, with reference multiplicity.
"""
from collections import Counter

from pdf_exact_links import exact_link_failures, source_to_destination

aux = (
    r"\newlabel{eq:1.1}{{{1.1}}{4}{Chapter}{AMS.2}{}}" + "\n"
    + r"\newlabel{eq:1.2}{{{1.2}}{4}{Chapter}{AMS.3}{}}"
)
refs = ["1.1", "1.2", "1.1"]
correct = Counter({("1.1", "AMS.2"): 2, ("1.2", "AMS.3"): 1})
assert source_to_destination(aux) == {"1.1": "AMS.2", "1.2": "AMS.3"}
assert not exact_link_failures(refs, aux, correct)

# Both equations are on physical PDF page 4. A wrong-page-only validator
# would accept this misdirected click because the destination page is still 4.
swapped = correct.copy()
swapped[("1.1", "AMS.2")] -= 1
swapped[("1.1", "AMS.3")] += 1
errors = exact_link_failures(refs, aux, swapped)
assert errors and "incorrectly targeted" in errors[0], errors

# An additional valid link must not disguise a missing one.
masked = correct.copy()
masked[("1.2", "AMS.3")] -= 1
masked[("1.1", "AMS.2")] += 1
assert exact_link_failures(refs, aux, masked)

# Changing only visible numbering must fail.
wrong_number = correct.copy()
wrong_number[("1.2", "AMS.3")] -= 1
wrong_number[("1.1", "AMS.3")] += 1
assert exact_link_failures(refs, aux, wrong_number)

# Missing annotations and mismatched compiled labels must fail.
missing = correct.copy()
missing[("1.2", "AMS.3")] -= 1
assert exact_link_failures(refs, aux, missing)
bad_aux = aux.replace(r"\newlabel{eq:1.1}{{{1.1}}", r"\newlabel{eq:1.1}{{{1.99}}", 1)
try:
    exact_link_failures(refs, bad_aux, correct)
except ValueError:
    pass
else:
    raise AssertionError("wrong printed formula did not raise ValueError")

print("PASS QC6: exact AMS-target validation detects same-page wrong formula clicks")
