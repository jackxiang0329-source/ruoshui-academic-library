#!/usr/bin/env python3
"""Source-level exact QA for Collatz vector figures and bibliography OCR repair.

The plots are regenerated mathematical data, not scanned original art.
This check does not certify XeLaTeX/PDF visual quality or full source fidelity.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def accelerated_collatz(n):
    terms = [n]
    while n > 1:
        n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        terms.append(n)
        if len(terms) > 30000:
            raise AssertionError("Iteration unexpectedly long")
    return terms


def sample_digits(terms):
    v = [len(str(n)) for n in terms]
    positions = {0, len(v) - 1}
    for k in range(0, len(v), 12):
        e = min(len(v), k + 12)
        positions.update((k, min(range(k,e), key=lambda i:v[i]),
                              max(range(k,e), key=lambda i:v[i]), e-1))
    return [(i, v[i]) for i in sorted(positions)]


def check_ch03():
    a = accelerated_collatz(27)
    b = accelerated_collatz(10**100+1)
    c = accelerated_collatz(10**100+27)
    assert len(a) == 71 and max(a) == 4616
    assert len(b) == 1462 and len(c) == 1706
    assert 100 < max(c) / max(b) < 110
    assert len(str(b[0])) == 101 and len(str(c[0])) == 101

    p27=(ROOT/"figures/ch03-collatz-27.tex").read_text(encoding="utf-8")
    source_pts=[(int(x),int(y)) for x,y in re.findall(r"\\fill\[black\] \((\d+),(\d+)\)",p27)]
    assert source_pts == list(enumerate(a)), "Figure 3.1 must include every value"

    phuge=(ROOT/"figures/ch03-collatz-huge.tex").read_text(encoding="utf-8")
    paths=re.findall(
        r"\\draw\[very thin,blue!70!black\] plot coordinates \{([^}]+)\};",
        phuge)
    assert len(paths)==2,"Exactly two Figure 3.2 plots"
    for actual, seq in zip(paths,(b,c)):
        parsed=[(int(x),int(y)) for x,y in re.findall(r"\((\d+),(\d+)\)",actual)]
        assert parsed == sample_digits(seq), "Digit extrema sampling or numeric trajectory changed"
        assert parsed[0] == (0,101) and parsed[-1] == (len(seq)-1,1)

    ch3=(ROOT/"chapters/ch03.tex").read_text(encoding="utf-8")
    for fig in ("ch03-collatz-27","ch03-collatz-huge"):
        assert rf"\input{{figures/{fig}.tex}}" in ch3
    assert "共 $1462$ 项" in ch3 and "共 $71$ 项" in ch3
    assert "超过 $200$" not in ch3
    assert "图 3.1 的图题" not in ch3 and "图 3.2 的图题" not in ch3


def check_bibliography():
    bib=(ROOT/"backmatter/references.tex").read_text(encoding="utf-8")
    items=re.findall(r"^\\bibitem\{ref-(\d{3})\} (.*)$",bib,re.MULTILINE)
    assert [x for x,_ in items] == [f"{i:03d}" for i in range(1,311)]
    indexed=dict(items)
    assert r"\sum_{n=1}^{\infty}1/n^p" in indexed["059"]
    assert r"\sqrt{\phantom" not in bib
    assert r"\sqrt{2}" in indexed["115"] and r"\sqrt{2}" in indexed["289"]
    assert r"\sqrt{2}" not in indexed["114"] and r"\sqrt{2}" not in indexed["288"]
    assert "31–88." in indexed["114"] and "70–73." in indexed["288"]


if __name__ == "__main__":
    check_ch03()
    check_bibliography()
    print("Collatz exact-source plotted terms/decimal-digit extrema + bibliography OCR fixes: PASS")
