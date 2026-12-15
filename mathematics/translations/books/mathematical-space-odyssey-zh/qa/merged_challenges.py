#!/usr/bin/env python3
"""Recover original chapter challenge lists exactly after source consolidation."""
from pathlib import Path
import hashlib
import re

def read_challenge(root: Path, number: int) -> str:
    name = f"{number:02d}-challenges.tex"
    source = (root / "chapters" / f"{number:02d}-main.tex").read_text(encoding="utf-8")
    start = f"% --- BEGIN LEGACY CHALLENGES {name} ---"
    end = f"% --- END LEGACY CHALLENGES {name} ---"
    pattern = r"(?ms)^" + re.escape(start) + r"\n(.*?)^" + re.escape(end) + r"$"
    found = re.findall(pattern, source)
    assert len(found) == 1, ("missing/repeated challenges", name)
    sha_line, separator, wrapped = found[0].partition("\n")
    assert separator and sha_line.startswith("% Legacy Git blob SHA: "), name
    assert wrapped.endswith("\n"), ("missing separator newline", name)
    restored = wrapped[:-1]  # remove one newline introduced at join boundary
    blob = restored.encode("utf-8")
    current = hashlib.sha1(b"blob " + str(len(blob)).encode("ascii") + b"\0" + blob).hexdigest()
    recorded = sha_line.removeprefix("% Legacy Git blob SHA: ")
    assert current == recorded, ("challenge source SHA mismatch", name, current, recorded)
    return restored
