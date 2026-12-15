#!/usr/bin/env python3
"""Zorich 2011 companion: structure, source mapping and numerical spot checks.

Pass means only these checks passed. It does NOT certify the proofs,
textbook fidelity, XeLaTeX compilation, PDF layout or publication rights.
"""
from __future__ import annotations
import csv
import hashlib
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "A": ("extensions-part-i.tex", 12, "拓展"),
    "B": ("extensions-part-ii.tex", 14, "拓展"),
    "C": ("extensions-part-iii.tex", 16, "拓展"),
    "D": ("extensions-part-iv.tex", 20, "深化"),
    "E": ("extensions-part-v.tex", 18, "深化"),
    "F": ("extensions-part-vi.tex", 18, "深化"),
    "G": ("extensions-part-vii.tex", 20, "深化"),
    "H": ("extensions-part-viii.tex", 20, "深化"),
    "I": ("extensions-part-ix.tex", 20, "深化"),
    "J": ("extensions-part-x.tex", 20, "专题"),
    "K": ("extensions-part-xi.tex", 20, "专题"),
    "L": ("extensions-part-xii.tex", 20, "专题"),
}
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
EXPECTED_BOOK = ("1", "2", "3", "4", "5", "6(a)", "6(b)",
                 "6(c)", "6(d)", "7", "8", "9", "10")


def tex_sanity(filename: str, source: str) -> None:
    """Conservative delimiter balance, not a TeX parser."""
    braces = displays = inline_paren = dollars = 0
    for lineno, line in enumerate(source.splitlines(), 1):
        j = 0
        while j < len(line):
            ch = line[j]
            if ch == "%":
                break
            if ch == "\\" and j + 1 < len(line):
                following = line[j + 1]
                if following == "[":
                    displays += 1
                elif following == "]":
                    displays -= 1
                    if displays < 0:
                        raise AssertionError(f"{filename}:{lineno}: stray display close")
                elif following == "(":
                    inline_paren += 1
                elif following == ")":
                    inline_paren -= 1
                    if inline_paren < 0:
                        raise AssertionError(f"{filename}:{lineno}: stray inline math close")
                j += 2
                continue
            if ch == "{":
                braces += 1
            elif ch == "}":
                braces -= 1
                if braces < 0:
                    raise AssertionError(f"{filename}:{lineno}: stray brace")
            elif ch == "$":
                dollars ^= 1
            j += 1
    if (braces, displays, inline_paren, dollars) != (0, 0, 0, 0):
        raise AssertionError(
            f"{filename}: unmatched delimiters {braces}/{displays}/"
            f"{inline_paren}/{dollars}"
        )


ORIGINALS = (
    ("solutions.tex", "dc0e7160fb50e9d34f994b19ace66b23cdf56718", 9445),
    ("extensions-part-i.tex", "55434f8c0b44e2d7e24cc043fe75010304c06e5f", 8651),
    ("extensions-part-ii.tex", "75f5b1ca63e9c7011b5fd0ad856863e68958a094", 10124),
    ("extensions-part-iii.tex", "14569dbbdabe7f5ada63a9516226e3fe4a17b320", 11364),
    ("extensions-part-iv.tex", "1843abc983ae96c189a0973db16f9934be32aac2", 13431),
    ("extensions-part-v.tex", "b35ca7b615b0af30e07ca9365c0f97ec22bbae44", 12256),
    ("extensions-part-vi.tex", "b27a08bac25e799df0fe5577fd5620930a26f6a1", 12382),
    ("extensions-part-vii.tex", "e910ac60bdd31c5f99934454249e83ed1fc139f0", 12531),
    ("extensions-part-viii.tex", "5d8cd1efb400491faa118d6181de47d33fd0d2a0", 12254),
    ("extensions-part-ix.tex", "45acc99a1366e17cb471cfa3ad5c2660f98f9cdc", 13647),
    ("extensions-part-x.tex", "98f2f70657d80dbe40b6eaeb82519323e711d7c8", 12321),
    ("extensions-part-xi.tex", "4eeae3067a7361b2ffb4fd710df763c9ee16c00f", 12894),
    ("extensions-part-xii.tex", "64e2e8b14a36d7f91f756d92b25a5da16a4fd38f", 12794),
)

def original_sources():
    data = (ROOT / "solutions.tex").read_bytes()
    found = {}
    pattern = re.compile(
        rb"^% === BEGIN ZORICH ([\w-]+\.tex) SHA ([a-f0-9]{40}) BYTES (\d+) ===\n"
        rb"(.*?)^% === END ZORICH \1 ===\n", re.M | re.S)
    blocks = list(pattern.finditer(data))
    assert len(blocks) == len(ORIGINALS), "wrong merged source inventory"
    assert data[blocks[0].start():] == b"".join(m[0] for m in blocks)
    for match, expected in zip(blocks, ORIGINALS):
        name, sha, size = match[1].decode(), match[2].decode(), int(match[3])
        assert (name, sha, size) == expected
        raw = match[4]
        assert raw[size:] in (b"", b"\n")
        raw = raw[:size]
        assert len(raw) == size
        assert hashlib.sha1(b"blob " + str(size).encode() + b"\0" + raw).hexdigest() == sha
        assert name == "solutions.tex" or not (ROOT / name).exists()
        found[name] = raw.decode("utf-8")
    return found


def check_structure() -> None:
    sources = original_sources()
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    for filename, source in [("main.tex", main), *sources.items()]:
        if CONTROL.search(source):
            raise AssertionError(f"{filename}: forbidden control character")
        tex_sanity(filename, source)
    if main.count(r"\begin{document}") != 1 or main.count(r"\end{document}") != 1:
        raise AssertionError("main.tex must be a single document")
    assert re.findall(r"(?m)^\\input\{([^{}]+)\}$", main) == ["solutions.tex"]
    original = sources["solutions.tex"]
    numbers = [int(s) for s in re.findall(r"\\section\*\{习题 (\d+)：", original)]
    if numbers != list(range(1, 11)):
        raise AssertionError(f"the book exercises have drifted: {numbers}")
    if "质量流率" not in original or "Poiseuille" not in original:
        raise AssertionError("book exercise 5 dimension warning was lost")
    if "频率谱" not in original:
        raise AssertionError("book exercise 9 frequency-spectral warning was lost")

    total_extensions = 0
    for group, (filename, expected, prefix) in GROUPS.items():
        source = sources[filename]
        pattern = rf"\\subsection\*\{{{prefix} {group}-(\d{{2}})："
        keys = [int(s) for s in re.findall(pattern, source)]
        if keys != list(range(1, expected + 1)):
            raise AssertionError(f"{group} numbering error: {keys}")
        if source.count(r"\paragraph{解答}") != expected:
            raise AssertionError(f"{group} missing an answer block")
        if "原创" not in source:
            raise AssertionError(f"{group} lost its authorial provenance")
        total_extensions += expected

    if total_extensions != 218:
        raise AssertionError(f"218 extensions expected, got {total_extensions}")
    if 10 + total_extensions != 228:
        raise AssertionError("total count mismatch")

    # Every original companion problem must have an explicit unreviewed ledger row.
    extension_ledger = ROOT / "qa" / "extension-ledger.csv"
    with extension_ledger.open(encoding="utf-8", newline="") as fh:
        extension_rows = list(csv.DictReader(fh))
    expected_ids = [
        f"{group}-{number:02d}"
        for group, (_path, amount, _label) in GROUPS.items()
        for number in range(1, amount + 1)
    ]
    observed_ids = [row["problem_id"] for row in extension_rows]
    if observed_ids != expected_ids:
        raise AssertionError("original companion registry does not match A-L source numbering")
    for row in extension_rows:
        group = row["problem_id"].split("-")[0]
        if (row["source_tex"] != "solutions.tex"
                or row["provenance"] != "编者原创"
                or row["solution_status"] != "已录入题解"
                or row["independent_review_status"] != "待独立数学终验"):
            raise AssertionError(f"incorrect provenance or QA status: {row['problem_id']}")

    ledger = ROOT / "qa" / "book-exercise-ledger.csv"
    with ledger.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if tuple(reader.fieldnames or ()) != (
            "exercise_id", "pdf_pages", "printed_pages",
            "source_checked", "math_status", "notes"
        ):
            raise AssertionError("book ledger schema was changed")
        rows = list(reader)
    ids = tuple(row["exercise_id"] for row in rows)
    if ids != EXPECTED_BOOK:
        raise AssertionError(f"source ledger should contain 13 positions: {ids}")
    if len({x["exercise_id"] for x in rows}) != len(rows):
        raise AssertionError("duplicate book exercise in ledger")
    if any(x["math_status"] != "待独立数学终验" for x in rows):
        raise AssertionError("source check must not be misrepresented as mathematics certification")

    needed = ["README.md", "progress.md", "quality-check.md", "source-map.md"]
    for filename in needed:
        if not (ROOT / filename).is_file():
            raise AssertionError(f"missing {filename}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if not all(key in readme for key in ("228", "218", "60", "原创")):
        raise AssertionError("README not synchronized with the latest batch")


def numerical_spots() -> None:
    # Book 9: frequency-spectrum peak solves x=3(1-e^-x).
    low, high = 2.0, 3.0
    for _ in range(75):
        mid = (low + high) / 2
        if 3 * (1 - math.exp(-mid)) - mid > 0:
            low = mid
        else:
            high = mid
    if abs((low + high) / 2 - 2.821439372122) > 1e-10:
        raise AssertionError("Planck spectrum peak mismatch")

    # Book 10 uses h (not hbar).
    h, grav, c = 6.625e-34, 6.67e-11, 2.997925e8
    for got, reference in (
        (math.sqrt(h * grav / c**3), 4.050e-35),
        (math.sqrt(h * grav / c**5), 1.351e-43),
        (math.sqrt(h * c / grav), 5.457e-8),
    ):
        if abs(got / reference - 1) >= 0.001:
            raise AssertionError("book 10 natural units check failed")

    # G-05 viscous Burgers stationary traveling wave ODE.
    uminus, uplus, nu = 3.0, 1.0, 0.5
    for x in (-2.0, -0.3, 0.0, 0.7, 2.0):
        a = (uminus - uplus) * x / (4 * nu)
        u = (uminus + uplus) / 2 - (uminus - uplus) / 2 * math.tanh(a)
        dudx = -(uminus - uplus)**2 / (8 * nu) * (1 - math.tanh(a)**2)
        residual = nu * dudx - 0.5 * (u - uminus) * (u - uplus)
        if abs(residual) > 1e-12:
            raise AssertionError("G-05 Burgers profile residual")

    # H-03: unit sphere fourth moment identity.
    for n in (2, 3, 10, 50):
        a = 3 / (n * (n + 2))
        b = 1 / (n * (n + 2))
        if abs(n * a + n * (n-1) * b - 1) > 1e-12:
            raise AssertionError("H-03 sphere fourth moment")

    # H-10: finite population correction; all items drawn gives zero variance.
    n, k, sample = 100, 30, 100
    p = k / n
    variance = sample * p * (1-p) * (n-sample) / (n-1)
    if variance != 0.0:
        raise AssertionError("H-10 population variance")

    # I-08: Maxwell mean speed is less than root-mean-square speed.
    mean_speed = math.sqrt(8/math.pi)
    rms_speed = math.sqrt(3)
    if not 0 < mean_speed < rms_speed:
        raise AssertionError("I-08 mean / RMS relation")

    # I-20: circle of area |z| attains the CC lower bound.
    for z in (0.0, 0.2, 1.0, 50.0):
        radius = math.sqrt(abs(z)/math.pi)
        circumference = 2*math.pi*radius
        lower_bound = 2*math.sqrt(math.pi*abs(z))
        if abs(circumference-lower_bound) > 1e-12:
            raise AssertionError("I-20 CC distance equality")

    # J-13: finite-depth group speed lies between half and full phase speed.
    for q in (0.01, 0.1, 1.0, 10.0):
        ratio = 0.5 * (1 + 2*q/math.sinh(2*q))
        if not 0.5 < ratio < 1.0:
            raise AssertionError("J-13 group-speed ratio")

    # K-13: Bernoulli Pinsker and K-16: symmetric binary rate distortion.
    for p, q in ((0.1, 0.7), (0.5, 0.5), (0.9, 0.2)):
        divergence = p*math.log(p/q)+(1-p)*math.log((1-p)/(1-q))
        if divergence+1e-14 < 2*(p-q)**2:
            raise AssertionError("K-13 Pinsker inequality")
    for d in (0.0, 0.1, 0.2, 0.5):
        entropy = 0.0 if d in (0.0, 1.0) else (
            -d*math.log2(d)-(1-d)*math.log2(1-d)
        )
        if not 0 <= 1-entropy <= 1:
            raise AssertionError("K-16 rate-distortion range")

    # L-01: finite hot reservoir reversible exergy, L-03 Otto efficiency.
    for a in (1.01, 1.5, 3.0, 100.0):
        exergy_factor = a-1-math.log(a)
        if not 0 < exergy_factor < a-1:
            raise AssertionError("L-01 reservoir exergy")
    for compression in (2.0, 10.0, 100.0):
        efficiency = 1-compression**(-0.4)
        if not 0 < efficiency < 1:
            raise AssertionError("L-03 Otto efficiency")

    # E-05 fourth moment and F-18 second-law examples from prior batches.
    if abs((2/5+6/9)-(2/3)**2-28/45) > 1e-12:
        raise AssertionError("E-05 fourth moment")
    for t1,t2 in ((100.,300.), (300.,300.), (10.,1500.)):
        tf=(t1+t2)/2
        if math.log(tf/t1)+math.log(tf/t2) < -1e-12:
            raise AssertionError("F-18 entropy production")


if __name__ == "__main__":
    try:
        check_structure()
        numerical_spots()
    except (OSError, ValueError, UnicodeError, csv.Error, AssertionError) as exc:
        print("STRUCTURE QA FAIL:", exc, file=sys.stderr)
        sys.exit(1)
    print("STRUCTURE QA PASS: 10 actual book exercises (13 source slots), "
          "218 original companion problems (A-L) = 228 problems overall, 218 review ledger rows. "
          "No claim of independent mathematical or PDF certification.")
