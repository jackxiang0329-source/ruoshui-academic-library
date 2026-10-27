#!/usr/bin/env python3
"""Slinko five-stage remediation 3/5: data, tables, ciphertext and answers.

All checks use exact Python integer/finite-field arithmetic without network,
GAP, numpy or sympy. Validates values extracted from actual TeX source:
- four malformed-looking original ElGamal ciphertext representatives
- the FALSE printed 15-row 2-IPP fingerprint example and disjoint parents
- Golay 12x24 matrix all 4096 codewords and systematic first 12 columns
- binary BCH 5x15 generator, all 32 codewords and stated polynomial
- ternary BCH 4x8 generator, all 81 codewords, GF(9) relation, d_min >= 4
- ternary H2 syndrome and the corrected systematic generator
- Fitingof exact combinatorial ranks and codewords
Unrun XeLaTeX, unavailable GitHub runners and PDF visual inspection are NOT PASS.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path
import re
from merged_tex import from_chapters

BOOK = Path(__file__).resolve().parents[1]


def tex(name):
    return from_chapters(BOOK, name)


def test_elgamal():
    src = tex("ch4_3.tex")
    p = 112211293740262525327
    raw = [
        (109247194023665333196, 1176253216713736656587021548404671132096),
        (106327406037146532225, 1761120487089701330655633148625834924019),
        (7466307393140907153, 326143913360704463304844857246247116890),
        (9229617509201388951, 37580022640750556252639107007714521998),
    ]
    expected_c2 = [
        90821926899215064920, 25353549035696229105,
        74650552054684204136, 46138243617784248021,
    ]
    secret = 39337370770196487501
    expected_messages = [
        11221129374026252528, 40352528191321394019,
        40212415334018192338, 401825281130192538,
    ]
    char_map = dict((i+11,chr(i+65)) for i in range(26))
    char_map.update({37:",", 38:".", 39:"!", 40:" "})
    decoded = ""
    for (x, y), residue, plain in zip(raw, expected_c2, expected_messages):
        assert str(x) in src and str(y) in src
        assert y > p
        assert y % p == residue
        assert 0 <= residue < p
        assert str(residue) in src and str(plain) in src
        assert gcd(x, p) == 1
        assert y*pow(pow(x, secret, p), -1, p) % p == plain
        pairs = str(plain)
        assert len(pairs) % 2 == 0
        decoded += "".join(char_map[int(pairs[i:i+2])]
                           for i in range(0, len(pairs), 2))
    assert pow(3,secret,p) == 2014
    assert decoded == "ALAS, POOR YORICK! I KNEW HIM. HORATIO."
    assert "译校独立核验（非原书所附答案）" in src
    return len(raw), decoded


def test_fingerprint_false_example():
    src = tex("ch7_3_3.tex")
    pat = r"\\mathbf c_(?:\{(\d+)\}|(\d+))=\(([^)]*)\)"
    rows = {}
    for raw_index, alt_index, body in re.findall(pat, src):
        index = int(raw_index or alt_index)
        if 1 <= index <= 15 and r"\," in body:
            values = tuple(map(int,re.findall(r"\d+",body)))
            if len(values) == 5:
                rows[index] = values
    assert len(rows) == 15, rows
    assert rows[12] == rows[13]
    unique = sorted(set(rows.values()))
    assert len(unique) == 14
    distances = Counter(sum(x != y for x,y in zip(a,b))
                        for a,b in combinations(unique,2))
    assert distances[2] == 1 and min(distances) == 2
    assert distances == Counter({4:84,5:4,3:2,2:1})
    descendant = (2,1,1,4,3)
    def in_envelope(parents):
        return all(v in set(coords) for v,coords in
                   zip(descendant, zip(*parents)))
    assert in_envelope((rows[1],rows[6]))
    assert in_envelope((rows[7],rows[9]))
    assert set((1,6)).isdisjoint((7,9))
    assert r"\textbf{原书对此码的结论不成立。}" in src
    assert "不能作为定理 7.3.3 的应用实例" in src
    return len(rows), len(unique), min(distances)


def test_golay():
    src = tex("ch7_1_4.tex")
    source_rows = [m for m in re.findall(r"(?m)^([01]{24})",src)]
    assert len(source_rows)==12,source_rows
    assert all(len(row)==24 for row in source_rows)
    for i,word in enumerate(source_rows):
        assert word[:12] == "".join("1" if j==i else "0"
                                   for j in range(12))
    source_ints=[int(row,2) for row in source_rows]
    weights=Counter()
    words=set()
    for bits in product((0,1),repeat=12):
        word=0
        for i,bit in enumerate(bits):
            if bit: word ^= source_ints[i]
        words.add(word)
        weights[word.bit_count()]+=1
    assert len(words)==4096
    assert weights==Counter({0:1,8:759,12:2576,16:759,24:1})
    answer=tex("ch11_7_1_4.tex")
    assert r"G=[\,I_{12}\mid A\,]" in answer
    assert r"E(\mathbf a)=\mathbf aG" in answer
    return len(words),dict(sorted(weights.items()))


def polynomial_mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%p
    return c


def code_metrics(rows,base):
    k=len(rows);n=len(rows[0])
    assert all(len(r)==n for r in rows)
    seen=set()
    weights=Counter()
    for msg in product(range(base),repeat=k):
        word=tuple(sum(msg[i]*rows[i][j]
                       for i in range(k))%base for j in range(n))
        seen.add(word)
        weights[sum(x!=0 for x in word)]+=1
    assert len(seen)==base**k
    return len(seen),min(i for i in weights if i),weights


def test_bch_binary():
    src=tex("ch11_7_1_8.tex")
    # m1=t4+t3+1, m3=t4+t3+t2+t+1, m5=t2+t+1.
    g=polynomial_mul(polynomial_mul(
        [1,0,0,1,1],[1,1,1,1,1],2),[1,1,1],2)
    assert [i for i,z in enumerate(g) if z] == [0,2,5,6,8,9,10]
    assert r"t^{10}+t^9+t^8+t^6+t^5+t^2+1" in src
    assert r"m_3(t)&=t^4+t^3+t^2+t+1" in src
    # 5 generator rows shifted by one, length 15.
    rows = [([0]*i+g+[0]*(4-i)) for i in range(5)]
    nwords,d,weights=code_metrics(rows,2)
    assert nwords==32 and d==7
    for row in rows:
        rendered="&".join(map(str,row))
        assert rendered in src
    target=tuple(sum(row[j] for row in rows)%2 for j in range(15))
    assert target == (1,1,0,0,0,0,1,0,1,0,0,1,1,0,1)
    return nwords,d


def test_bch_ternary():
    src=tex("ch11_7_2_2.tex")
    # (t2+2t+2)(t2+1)=t4+2t3+2t+2 mod 3.
    g=polynomial_mul([2,2,1],[1,0,1],3)
    assert g==[2,2,0,2,1]
    assert r"t^4+2t^3+2t+2" in src
    rows=[[0]*i+g+[0]*(3-i) for i in range(4)]
    nwords,d,weights=code_metrics(rows,3)
    assert nwords==81 and d==4, (nwords,d)
    for row in rows:
        assert "&".join(map(str,row)) in src
    assert r"x^2=x+1" in src
    return nwords,d


def test_ternary_syndromes():
    src=tex("ch11_7_2_1.tex")
    H=((1,2,1,2,1,1),(1,2,1,0,2,2),(2,1,0,1,0,1))
    G=((1,0,0,2,2,2),(0,1,0,1,1,1),(0,0,1,2,0,1))
    columns=list(zip(*H))
    values={tuple(t*x%3 for x in col) for col in columns for t in(1,2)}
    assert len(values)==12 and all(any(col) for col in columns)
    assert all(sum(a*b for a,b in zip(h,g))%3==0 for h in H for g in G)
    assert code_metrics(G,3)[0]==27
    y=(0,2,2,2,2,2)
    syn=tuple(sum(a*b for a,b in zip(h,y))%3 for h in H)
    assert syn==(2,2,0)
    assert syn==tuple(2*x%3 for x in columns[2])
    assert r"\mathbf c=(0,2,0,2,2,2)" in src
    return len(values)


def test_fitingof():
    src=tex("ch11_8_2_4.tex")
    y="000000100000100"
    x="000100001001000"
    assert len(y)==len(x)==15
    assert [i+1 for i,b in enumerate(y) if b=="1"]==[7,13]
    assert [i+1 for i,b in enumerate(x) if b=="1"]==[4,9,12]
    assert comb(8,2)+comb(2,1)==30
    assert comb(11,3)+comb(6,2)+comb(3,1)==183
    assert "00100011110" in src and y in src
    assert "0011010110111" in src and x in src
    return 2


def main():
    result={
        "ElGamal":test_elgamal(),
        "broken 2-IPP example":test_fingerprint_false_example(),
        "Golay":test_golay(),
        "binary BCH":test_bch_binary(),
        "ternary BCH":test_bch_ternary(),
        "GF3 syndromes":test_ternary_syndromes(),
        "Fitingof":test_fitingof(),
    }
    for k,v in result.items():
        print("PASS",k,v)
    print("PASS remediation stage 3/5 mathematics and source checks (not PDF/CI)")


if __name__=="__main__":
    main()
