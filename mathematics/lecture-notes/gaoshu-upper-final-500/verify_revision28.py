#!/usr/bin/env python3
"""第二十八轮非计算题及补充关键式检查；全称证明见正文。"""
import sympy as S
x=S.symbols('x',positive=True)
checks=[]
for j in range(1,7):
    d=S.diff(S.exp(-1/x**2),x,j)
    assert S.limit(d/x,x,0,dir='+')==0,j
    checks.append('PD046-flat-'+str(j))
assert S.exp(-1)>0;checks.append('PD046-positive')
print(f'{len(checks)}/{len(checks)} 通过')
