#!/usr/bin/env python3
"""第58批：隐式正根的两类敏感度及共享 TSV 结构门禁。"""
import csv
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

import mpmath as mp
import sympy as sp

u=sp.symbols("u", positive=True)
a=1/u-u*u
A=-1/sp.diff(a,u)
R=A/u
assert sp.simplify(sp.diff(A,u)-2*u*(1-u**3)/(2*u**3+1)**2)==0
assert sp.simplify(sp.diff(R,u)-(1-4*u**3)/(2*u**3+1)**2)==0
r=sp.root(4,3)
assert A.subs(u,1)==sp.Rational(1,3)
assert sp.simplify(R.subs(u,1/r)-2/(3*r))==0
assert sp.simplify(a.subs(u,1/r)-3/r**2)==0

mp.mp.dps=75
def root(parameter):
    lo,hi=mp.mpf(0),mp.sqrt(abs(parameter)+2)+1
    for _ in range(248):
        mid=(lo+hi)/2
        if 1/mid-mid*mid>parameter: lo=mid
        else: hi=mid
    return (lo+hi)/2

scale=mp.root(4,3)
d=mp.mpf("1e-20")
samples=0
for par in [mp.mpf(j)/8 for j in range(-40,41)]+[3/scale**2, mp.mpf("10000"),mp.mpf("-10000")]:
    z=root(par)
    lo,hi=root(par-d),root(par+d)
    assert abs(z**3+par*z-1)<mp.mpf("1e-62")
    assert abs((lo-hi)/(2*d)-z*z/(1+2*z**3))<mp.mpf("1e-36")
    assert abs((mp.log(lo)-mp.log(hi))/(2*d)-z/(1+2*z**3))<mp.mpf("1e-36")
    assert z*z/(1+2*z**3)<=mp.mpf(1)/3+mp.mpf("1e-70")
    assert z/(1+2*z**3)<=2/(3*scale)+mp.mpf("1e-70")
    samples+=1

rootdir=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(rootdir))
from assemble import REGISTER, REGISTER_FIELDS, read_tsv
from verify_final_review import REVIEW_FIELDS, REVIEW_LEDGER, validate_review
assert validate_review(rootdir).total==500

with TemporaryDirectory() as tmpdir:
    tmp=Path(tmpdir)
    (tmp/REVIEW_LEDGER).parent.mkdir()
    for path in (REVIEW_LEDGER,REGISTER):
        shutil.copyfile(rootdir/path,tmp/path)
    total=0
    for path,fields in [(REVIEW_LEDGER,REVIEW_FIELDS),(REGISTER,REGISTER_FIELDS)]:
        p=tmp/path
        original=p.read_bytes()
        with p.open(encoding="utf-8",newline="") as f:
            lines=list(csv.reader(f,delimiter="\t"))
        assert len(list(read_tsv(p,fields,"测试表")))==500
        for action in ("bad-header","missing-cell","extra-cell","duplicate-id"):
            bad=[row[:] for row in lines]
            if action=="bad-header":
                bad[0][0],bad[0][1]=bad[0][1],bad[0][0]
            elif action=="missing-cell":
                bad[1].pop()
            elif action=="extra-cell":
                bad[1].append("多余列")
            else:
                bad[2][0]=bad[1][0]
            with p.open("w",encoding="utf-8",newline="") as f:
                csv.writer(f,delimiter="\t",lineterminator="\n").writerows(bad)
            before=p.read_bytes()
            try:
                validate_review(tmp)
            except SystemExit as exc:
                msg=str(exc)
                assert {"bad-header":"列名","missing-cell":"列数","extra-cell":"列数","duplicate-id":"题号"}[action] in msg
            else:
                raise AssertionError(f"错误台账被接受：{path} {action}")
            assert p.read_bytes()==before
            p.write_bytes(original)
            total+=1
    assert validate_review(tmp).total==500
print(f"第58批通过：5 项符号检查、{samples} 组高精度根和差商、{total} 种台账结构故障均拒绝。")
