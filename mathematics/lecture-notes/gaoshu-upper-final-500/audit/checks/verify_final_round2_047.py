"""第47批：分段弧长独立复算，台账结构校验与发布门禁共用回归。"""
import csv
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from verify_final_review import validate_review
from verify_topics import REGISTER


def check_arc():
    x,r=sp.symbols("x r", real=True)
    p=x/2*sp.sqrt(1+4*x*x)+sp.log(2*x+sp.sqrt(1+4*x*x))/4
    assert sp.simplify(sp.diff(p,x)-sp.sqrt(1+4*x*x))==0
    assert all((v**3-3*v)==w for v,w in zip([-2,-1,1,2],[-2,2,-2,2]))
    for t in (-1,1):
        # |u'(t+r)|/|r| = 3|2t+r| at a turning point.
        assert sp.limit(3*sp.Abs(2*t+r)*sp.sqrt(1+4*((t+r)**3-3*(t+r))**2),r,0)==6*sp.sqrt(17)
    mp.mp.dps=50
    u=lambda t:t**3-3*t
    speed=lambda t:abs(3*(t*t-1))*mp.sqrt(1+4*u(t)**2)
    adj=lambda z: mp.quad(lambda x:mp.sqrt(1+4*x*x),[0,z])
    j=adj(mp.mpf(2))
    for i in range(1,49):
        b=mp.mpf(i)/12-2
        bounds=[mp.mpf(-2),*[x for x in (-1,1) if x<b],b]
        direct=mp.quad(speed,bounds)
        dist= (j+adj(u(b)) if b<=-1 else (3*j-adj(u(b)) if b<=1 else 5*j+adj(u(b))))
        covered=mp.quad(lambda x:mp.sqrt(1+4*x*x),[-2,u(b) if b<=-1 else 2])
        assert abs(dist-direct)<mp.mpf("1e-37") and abs(covered-(dist if b<=-1 else 2*j))<mp.mpf("1e-37"), (b, dist-direct)
        ratio=direct/covered
        assert ((ratio<2 and abs(ratio-2)>mp.mpf("1e-37")) if b<1
                else (abs(ratio-2)<mp.mpf("1e-37") if b==1 else ratio>2))
    print("JS082: exact turning limits and 48 independent arc/trajectory quadratures passed.")


def check_ledger():
    src=ROOT/"audit/final-review.tsv"
    with src.open(encoding="utf-8", newline="") as f:
        reader=csv.DictReader(f,delimiter="\t")
        rows=list(reader); fields=reader.fieldnames
    with TemporaryDirectory() as tmp:
        base=Path(tmp)
        shutil.copyfile(ROOT/REGISTER,base/REGISTER)
        target=base/"audit/final-review.tsv"
        target.parent.mkdir()
        def write():
            with target.open("w", encoding="utf-8", newline="") as f:
                wr=csv.DictWriter(f,fields,delimiter="\t")
                wr.writeheader();wr.writerows(rows)
        write()
        current=validate_review(base)
        assert current.blocked == sum(r["冻结状态"]!="已冻结" for r in rows)
        assert ("发布阻断：" in current.report(release=True)) == (current.blocked>0)
        for r in rows:
            for col in ("数学终审","难度终审","实质去重终审"):
                r[col]="通过"
            r["冻结状态"]="已冻结"
            r["证据或问题"]="测试用例，不是实际验收"
        write()
        complete=validate_review(base)
        assert complete.blocked==0 and "最终冻结 500/500" in complete.report(release=True)
        rows[0]["难度终审"]="需整改"
        write()
        try:
            validate_review(base)
        except SystemExit as e:
            assert "冻结状态不一致" in str(e)
        else:
            raise AssertionError("corrupt ledger accepted")
    print("Ledger: current, synthetic fully frozen, and inconsistent inputs verified.")


if __name__=="__main__":
    check_arc()
    check_ledger()
