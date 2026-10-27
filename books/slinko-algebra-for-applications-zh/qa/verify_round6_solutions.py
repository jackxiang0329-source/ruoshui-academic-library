#!/usr/bin/env python3
"""Slinko edition 2: Chapter 11 source arithmetic checks.
Does not certify full translation, all GAP sessions or PDF compilation.
"""
from pathlib import Path
from merged_tex import verify_bundle

ROOT = Path(__file__).resolve().parents[1]

def check():
    # Original Appendix proof corrections and exercise-answer discrepancies.
    assert (4429 % 26, 4429 % 68) == (9, 9)
    assert (35 % 26, 35 % 68) == (9, 35)
    assert int("1100101", 2) == 101
    for n in range(1, 32):
        z = pow(72, 2*n+2, 25)-pow(47, 2*n, 25)+pow(28, 2*n-1, 25)
        assert z % 25 == 0

    # Hill cipher K^2 - I = [[4,4],[4,4]] over Z26.
    K = ((11, 12), (12, 11))
    def transform(x, y):
        return ((11*x+12*y)%26, (12*x+11*y)%26)
    fixed = [(x,y) for x in range(26) for y in range(26)
             if transform(*transform(x,y)) == (x,y)]
    assert len(fixed) == 52
    assert set(fixed) == {(x,y) for x in range(26) for y in range(26)
                          if (x+y)%13 == 0}
    assert (0,25) not in fixed

    # The original printed only 7 of 12 ciphertext blocks.
    enc = "WGVUUTGEPVRIMFTXMXMHCYTNGYMJJEEZKEWHLQQISDJYJCTYEUBYKFBWPBBE"
    K5 = [[1,2,3,4,5],[9,11,18,12,4],[1,2,8,23,3],
          [7,14,21,5,1],[5,20,6,5,0]]
    inv = [[21,16,22,25,11],[17,9,22,21,9],[6,10,23,17,20],
           [13,14,8,11,2],[22,2,3,4,17]]
    assert len(enc) == 60
    for i in range(5):
        for j in range(5):
            assert sum(K5[i][k]*inv[k][j] for k in range(5))%26 == int(i==j)
    nums = [ord(ch)-ord("A") for ch in enc]
    groups = [nums[k:k+5] for k in range(0,60,5)]
    out = []
    for c in groups:
        out.extend(sum(c[k]*inv[k][j] for k in range(5))%26 for j in range(5))
    decoded = "".join(chr(v+ord("A")) for v in out)
    assert decoded == "MATHEMATICIANSAREMACHINESFORCONVERTINGCOFFEEINTOTHEOREMSZZZZ"

    # An original exercise's exponent was mistranscribed and corrected.
    assert r"2^{\varphi(m)-1}" in (ROOT/"chapters/ch1_4.tex").read_text(encoding="utf-8")
    main = (ROOT/"main.tex").read_text(encoding="utf-8")
    assert r"\input{chapters/ch11_1.tex}" in main
    verify_bundle(ROOT, "ch11_1.tex")
    for n in ("ch11_2_1_1","ch11_2_1_2","ch11_2_1_3"):
        assert n + ".tex" in main

    print("Slinko chapter 11 source arithmetic regression: passed")

if __name__ == "__main__":
    check()
