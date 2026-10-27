#!/usr/bin/env python3
"""Source-independent exact regressions for Slinko solutions §§7.1–8.2.

Covers the original Chapter 7 errors corrected in Chinese translation, BCH
and finite-field algebra, syndrome checks, prefix-code constraints, Fitingof
rank coding and structural registration. Does not certify all mathematical
arguments, original diagrams, GAP execution or a compiled PDF.
"""
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import re
from merged_tex import MERGED, from_chapters, verify_bundle

ROOT = Path(__file__).resolve().parents[1]


def pmul(a, b, q=2):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j]+x*y)%q
    return c


def syndrome(H, v, q):
    return [sum(a*b for a,b in zip(row,v))%q for row in H]


def check():
    # §7.1.1, §7.1.2: radius-3 ball and weight-4 repetition error.
    assert sum(comb(7,i) for i in range(4)) == 64
    e = [1]*4+[0]*8
    assert all(sum(e[i+4*j] for j in range(3)) <= 1 for i in range(4))

    # §7.1.4 original linear code has minimum nonzero weight two.
    G4 = [[1,0,0,0,0,1],[0,1,0,0,1,0],[0,0,1,0,1,1]]
    words = {tuple(sum(u[j]*G4[j][i] for j in range(3))%2 for i in range(6))
             for u in product(range(2), repeat=3)}
    assert len(words)==8
    assert min(sum(w) for w in words if any(w))==2

    # §7.1.5: the English book's generator G is NOT orthogonal to H.
    H = [[0,0,1,1,1,0,1],[0,1,0,1,0,1,1],
         [1,0,0,0,1,1,1],[1,1,1,1,1,1,0]]
    wrongG = [[1,0,0,0,1,1,1],
              [0,1,0,0,1,0,1],
              [0,0,1,1,1,0,1]]
    assert any(any(syndrome(H,g,2)) for g in wrongG)
    G = [[1,0,0,1,0,0,1],
         [0,1,0,0,1,0,1],
         [0,0,1,0,0,1,1]]
    assert all(syndrome(H,g,2)==[0]*4 for g in G)
    assert len({tuple(row[j] for row in H) for j in range(7)}) == 7
    y1 = [1,1,0,1,0,0,1]
    y2 = [1,1,0,1,1,0,0]
    z  = [0,1,0,1,1,1,1]
    assert syndrome(H,y1,2)==[0,1,0,1]
    assert syndrome(H,y2,2)==[0,0,0,0]
    assert syndrome(H,z,2)==[1,0,1,0]
    assert [(H[r][0]+H[r][2])%2 for r in range(4)] == [1,0,1,0]

    # §7.1.6: all Hamming (4,7) single-error syndromes are distinct.
    Hamming = [[1,0,1,0,1,0,1],
               [0,1,1,0,0,1,1],
               [0,0,0,1,1,1,1]]
    assert len({tuple(r[i] for r in Hamming) for i in range(7)}) == 7

    # §7.1.7: a(x)g(x) HAS an x term, omitted in the author answer.
    encoded = pmul([1,0,1,0,1],[1,1,0,1])
    assert encoded == [1,1,1,0,1,0,0,1]
    assert encoded != [1,0,1,0,1,0,0,1]
    polyG = [[0]*k + [1,1,0,1] + [0]*(4-k) for k in range(5)]
    assert [sum(polyG[k][i] for k in (0,2,4))%2 for i in range(8)] == encoded

    # §7.1.8: exact (15,5) and (255,231) BCH generator products.
    m1=[1,0,0,1,1]
    m3=[1,1,1,1,1]
    m5=[1,1,1]
    bch15=pmul(pmul(m1,m3),m5)
    assert [i for i,v in enumerate(bch15) if v] == [0,2,5,6,8,9,10]
    bchG = [[0]*j+bch15+[0]*(4-j) for j in range(5)]
    assert ''.join(str(sum(row[i] for row in bchG)%2) for i in range(15)) \
           == "110000101001101"
    bch255=pmul(pmul(
        [1,0,1,1,1,0,0,0,1],
        [1,1,1,0,1,1,1,0,1]),
        [1,1,0,0,1,1,1,1,1])
    assert [i for i,v in enumerate(bch255) if v] == \
           [0,2,4,5,7,8,13,15,16,17,19,20,21,23,24]

    # §7.2.1 and §7.2.2 ternary syndrome and BCH generator.
    H3=[[1,2,1,2,1,1],
        [1,2,1,0,2,2],
        [2,1,0,1,0,1]]
    G3=[[1,0,0,2,2,2],
        [0,1,0,1,1,1],
        [0,0,1,2,0,1]]
    assert all(syndrome(H3,row,3)==[0]*3 for row in G3)
    assert syndrome(H3,[0,2,2,2,2,2],3)==[2,2,0]
    assert pmul([2,2,1],[1,0,1],3)==[2,2,0,2,1]

    # §7.3.1 envelope size and RS-based identifiable parent bound.
    X=[(1,1,1,0,0,0,2,2,2),
       (1,1,2,2,0,0,1,1,2),
       (1,2,2,0,2,0,1,2,0)]
    projections=[set(w[j] for w in X) for j in range(9)]
    assert prod(len(s) for s in projections)==128
    descendant=(1,1,2,0,0,0,1,2,2)
    for i,j in combinations(range(3),2):
        assert all(descendant[k] in (X[i][k],X[j][k]) for k in range(9))
    assert 17**4==83521 and 13>16*(1-1/2**2)
    assert [pow(3,k,17) for k in range(1,13)] == \
           [3,9,10,13,5,15,11,16,14,8,7,4]

    # §8.1.2, §8.1.3 Kraft sums, prefix freeness and Huffman cost.
    codes=["11","100","101","011","010","001","0001","00001","00000"]
    assert len(codes)==9
    assert all(not (a.startswith(b) or b.startswith(a))
               for a,b in combinations(codes,2))
    assert sum(2**(-len(w)) for w in codes)==1
    assert 3/4+2/8==1
    assert abs((.26+.24)*2+(.14+.13+.12+.11)*3-2.5)<1e-12
    assert 28+72==100 and 28/64+72/128==1

    # §8.2.3 and §8.2.4 Fitingof combination ranking.
    def rank(n, positions):
        w=len(positions)
        return sum(comb(n-pos,w-i) if n-pos>=w-i else 0
                   for i,pos in enumerate(positions))
    assert rank(7,[3,4,6,7]) == 2
    assert rank(15,[5,7,13]) == 150
    assert "0011"+format(150,"09b") == "0011010010110"
    assert rank(15,[4,9,12]) == 183
    assert "0011"+format(183,"09b") == "0011010110111"
    assert rank(15,[7,13]) == 30
    assert "0010"+format(30,"07b") == "00100011110"
    assert comb(7,4)+comb(4,3)+comb(3,2)+comb(1,1)==43

    # Every new translated source included once, ordered, with TeX balance.
    names = [f"ch11_7_1_{i}" for i in range(1,9)] + \
            ["ch11_7_2_1","ch11_7_2_2",
             "ch11_7_3_1","ch11_7_3_2","ch11_7_3_3",
             "ch11_8", "ch11_references"]
    main=(ROOT/"main.tex").read_text(encoding="utf-8")
    offsets=[main.index(r"\input{chapters/"+name+".tex}") for name in names]
    assert offsets==sorted(offsets)
    verify_bundle(ROOT, "ch11_8.tex")
    names += [n.removesuffix(".tex") for n in MERGED["ch11_8.tex"]]
    for name in names:
        s=from_chapters(ROOT, name+".tex")
        assert s.count(r"\[")==s.count(r"\]"), name
        assert not re.search(r"\\boxed(?!\{)",s), name
        stack=[]
        for op,env in re.findall(r"\\(begin|end)\{([A-Za-z*]+)\}",s):
            if op=="begin":
                stack.append(env)
            else:
                assert stack and stack.pop()==env,name
        assert not stack,name
    refs=(ROOT/"chapters/ch11_references.tex").read_text(encoding="utf-8")
    assert refs.count(r"\item ")==26
    print("Slinko coding and compression Chapter 11 regression: passed")


if __name__=="__main__":
    check()
