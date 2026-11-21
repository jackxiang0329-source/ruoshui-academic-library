"""Stable parsers for the rolling graduate-entrance source ledger.

Historic batch checks should establish their OWN source counts, then only assert
that the current project-wide ledger has not moved backwards. Otherwise every
new ingestion forces edits in all earlier QA scripts, which can mask real errors.
The newest batch-specific QA keeps checking the exact latest target.
"""
import re

TOTAL = re.compile(
    r"^\| \*\*合计\*\* \| \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \|[ \t]*$",
    re.MULTILINE,
)
OTHER = re.compile(
    r"^\| 博士家园各院校专卷（中科院专卷之外） \|[^\n]*\| (\d+) \| (\d+) \|[^\n]*$",
    re.MULTILINE,
)

def source_total(progress: str) -> int:
    match = TOTAL.search(progress)
    if match is None:
        raise AssertionError("missing total row in the current source ledger")
    return int(match.group(2))

def other_university_count(progress: str) -> int:
    match = OTHER.search(progress)
    if match is None:
        raise AssertionError("missing other-university source row")
    return int(match.group(2))
