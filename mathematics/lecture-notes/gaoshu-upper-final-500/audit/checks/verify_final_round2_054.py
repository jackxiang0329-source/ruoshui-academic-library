#!/usr/bin/env python3
"""第54批：窗口临界、有限尾差锐极形及统一回归入口。"""
import contextlib
import io
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch
import mpmath as mp

mp.mp.dps=75
bs=[mp.mpf(-7),-mp.mpf(16)/3,mp.mpf(-5),mp.mpf(0),mp.mpf(3)]
def E(n,x):
    return mp.pi-mp.atan(n*x)-mp.atan(n*(1-x))
for n in (40,200,1200,7000):
    assert abs(E(n,mp.mpf(".5"))-2*mp.atan(mp.mpf(2)/n))<mp.mpf("1e-68")
    for b in bs:
        theta=mp.mpf(4)/n+b/n**3
        c=mp.mpf(1)/n**2+mp.cot(theta)/n
        if b<=-mp.mpf(16)/3:
            assert theta<E(n,mp.mpf(".5")) and c>mp.mpf(".5")**2
        else:
            w=2*mp.sqrt(mp.mpf(".25")-c)
            r=mp.mpf(".5")-w/2
            assert abs(E(n,r)-theta)<mp.mpf("1e-66")
            assert abs(E(n,1-r)-theta)<mp.mpf("1e-66")
            assert E(n,r/2)>theta>E(n,mp.mpf(".5"))
            assert abs(n*w-mp.sqrt(mp.mpf(4)/3+b/4)) < mp.mpf(60)/n**2

weights=[F(1),F(2),F(7,2),F(8),F(19,2),F(15),F(50)]
epsilon=[F(1,k+2) for k in range(len(weights))]
for n,m in ((1,2),(2,5),(3,7),(5,7)):
    results=[]
    for signs in product((-1,1), repeat=len(weights)):
        b=[sign*bound for sign,bound in zip(signs,epsilon)]
        a=[b[0]]+[b[k]-weights[k-1]/weights[k]*b[k-1] for k in range(1,len(b))]
        for i in range(len(b)):
            assert sum(weights[k]*a[k] for k in range(i+1))/weights[i]==b[i]
        results.append(abs(sum(a[n:m])))
    sharp=epsilon[m-1]+weights[n-1]/weights[n]*epsilon[n-1]+sum(
        (1-weights[k]/weights[k+1])*epsilon[k] for k in range(n,m-1))
    assert max(results)==sharp

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import verify_all_math as runner
with patch.object(runner.subprocess,"run") as run, contextlib.redirect_stdout(io.StringIO()):
    runner.main()
    assert run.call_count == 1 + len(runner.collect_scripts())
    assert run.call_args_list[0].args[0] == [sys.executable, runner.TOPIC_CHECK]
    assert all(k.kwargs["check"] for k in run.call_args_list)
with patch.object(runner.subprocess,"run",side_effect=subprocess.CalledProcessError(1,"outdated topic data")) as run:
    try:
        runner.main()
    except subprocess.CalledProcessError:
        assert run.call_count==1
    else:
        raise AssertionError("topic pipeline failure didn't stop regression")
print("第54批通过：20组窗口参数与临界判断、512组有限尾段符号穷举、统一入口及失败即停。")

