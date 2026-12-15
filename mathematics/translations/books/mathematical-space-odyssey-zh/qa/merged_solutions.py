#!/usr/bin/env python3
"""Read exact legacy solutions after five-chapter LaTeX source consolidation."""
from pathlib import Path
import hashlib
import re

def read_solution(root: Path, chapter: int) -> str:
    name = f"solutions-{chapter:02d}.tex"
    bundle = 1 if chapter <= 5 else 6
    text = (root / "solutions" / f"solutions-{bundle:02d}.tex").read_text(encoding="utf-8")
    start = f"% --- BEGIN LEGACY SOLUTION {name} ---"
    end = f"% --- END LEGACY SOLUTION {name} ---"
    pattern = r"(?ms)^" + re.escape(start) + r"\n(.*?)^" + re.escape(end) + r"$"
    found = re.findall(pattern, text)
    assert len(found) == 1, ("missing or repeated solution section", name)
    sha_line, separator, wrapped = found[0].partition("\n")
    assert separator and sha_line.startswith("% Legacy Git blob SHA: "), name
    assert wrapped.endswith("\n"), ("missing separator before end marker", name)
    restored = wrapped[:-1]
    payload = restored.encode("utf-8")
    current = hashlib.sha1(b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload).hexdigest()
    expected = sha_line.removeprefix("% Legacy Git blob SHA: ")
    assert current == expected, ("solution Git SHA mismatch", name, current, expected)
    return restored
