#!/usr/bin/env python3
"""第55批：独立积分交叉验算和实际目录陈旧文件门禁。"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
import mpmath as mp

mp.mp.dps=60
def hp(v):
    return max(v,0)
def H(v):
    return hp(1-abs(v))
def K(l):
    return mp.mpf(4)/3*(hp(l+1)**mp.mpf("1.5")-2*hp(l)**mp.mpf("1.5")+hp(l-1)**mp.mpf("1.5"))
def L(l):
    return (hp(1-l)**2-2*hp(-l)**2+hp(-1-l)**2)/2
def central_quad(l):
    ends=sorted({mp.sqrt(hp(l-1)),mp.sqrt(hp(l)),mp.sqrt(hp(l+1))})
    return 2*sum(mp.quad(lambda t:H(l-t*t),[v,w]) for v,w in zip(ends,ends[1:]))
for l in map(mp.mpf,("-2","-1","-.7","0",".3","1","1.2","3","10","150")):
    assert abs(central_quad(l)-K(l))<mp.mpf("1e-53")
    ab=sorted({l-1,l,l+1})
    pieces=[(v,min(w,mp.mpf(0))) for v,w in zip(ab,ab[1:]) if v<0]
    limit=sum(mp.quad(lambda v:H(v-l),[v,w]) for v,w in pieces)
    assert abs(limit-L(l))<mp.mpf("1e-53")
    for e in map(mp.mpf,(".001",".00002")):
        actual=sum(mp.quad(lambda v:H(v-l)/mp.sqrt(1+e*v),[v,w]) for v,w in pieces)
        assert abs(actual-limit)<(1+abs(l))*e
for a in map(mp.mpf,(".02",".23",".77",".95")):
    for e in map(mp.mpf,(".001",".00005")):
        f=lambda v:H(v)/mp.sqrt(a+e*v)
        actual=mp.quad(f,[-1,0,1])
        assert abs(actual-a**(-mp.mpf(".5")))<e**2*a**(-mp.mpf("2.5"))
for n in (100,500,3000):
    assert abs(mp.sqrt(n)*K(mp.mpf(n))-1)<mp.mpf(1)/n**2

root=Path(__file__).resolve().parents[2]
copies=[*root.glob("0[1-5]-*.tex"), root/"assemble.py", root/"topic-register.tsv",
        root/"verify_all_math.py",root/"audit/checks/check_topic_pipeline.py"]
with tempfile.TemporaryDirectory(prefix="gaoshu-stale-gate-") as tmp:
    tmp=Path(tmp)
    for file in copies:
        dest=tmp/file.relative_to(root)
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(file,dest)
    shutil.copytree(root/"generated",tmp/"generated")
    stale=tmp/"generated/questions.tex"
    changed=stale.read_bytes()+b"\n"
    stale.write_bytes(changed)
    r=subprocess.run([sys.executable,"verify_all_math.py"],cwd=tmp,capture_output=True,text=True)
    assert r.returncode!=0 and "generated/questions.tex" in r.stderr
    assert "[1/" not in r.stdout and stale.read_bytes()==changed
print("第55批通过：20组尺度闭式交叉积分、20组贴端误差、8组单根误差、3组匹配尺度以及陈旧文件拒绝。")

