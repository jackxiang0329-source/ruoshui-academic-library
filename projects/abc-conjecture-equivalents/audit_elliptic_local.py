#!/usr/bin/env python3
"""Frey曲线完整局部闭式数据；通用PARI独立复核仍待执行。"""
from math import gcd, prod
from itertools import product
from collections import Counter
import json

def vp(n,p):
    if not n: return float('inf')
    n=abs(n); e=0
    while n%p==0: n//=p; e+=1
    return e

def inv(A):
    a,b,c,d,e=A
    b2=a*a+4*b; b4=a*c+2*d; b6=c*c+4*e
    b8=a*a*e+4*b*e-a*c*d+b*c*c-d*d
    c4=b2*b2-24*b4; c6=-b2**3+36*b2*b4-216*b6
    D=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    assert c4**3-c6*c6==1728*D
    return c4,c6,D,b2,b6,b8

def change(A,u,r,s,t):
    a,b,c,d,e=A
    B=(a+2*s,b-s*a+3*r-s*s,c+r*a+2*t,d-s*c+2*r*b-(t+r*s)*a+3*r*r-2*s*t,e+r*d+r*r*b+r**3-t*c-r*t*a-t*t)
    div=[u**j for j in (1,2,3,4,6)]
    if any(n%k for n,k in zip(B,div)): return None
    C=tuple(n//k for n,k in zip(B,div))
    I,J=inv(A),inv(C)
    assert I[:3]==tuple(j*u**k for j,k in zip(J[:3],(4,6,12)))
    return C

def scale2_criterion(a,b):
    """带符号本原Frey参数的闭式2处极小化判据。"""
    if b % 2 == 0:
        return b % 16 == 0 and a % 4 == 3
    if a % 2 == 0:
        return a % 16 == 0 and b % 4 == 1
    return (a+b) % 16 == 0 and a % 4 == 1

def minimal2(A):
    assert vp(inv(A)[0],2)==4
    for r,s,t in product(range(4),range(2),range(8)):
        B=change(A,2,r,s,t)
        if B is not None:
            assert vp(inv(B)[0],2)==0
            return B,True
    return A,False

def early_tate(A,p):
    c4,c6,D,b2,b6,b8=inv(A); n=vp(D,p)
    if n==0: return ('I0',0,1)
    if vp(c4,p)==0:
        # 计算节点切锥在剩余域中的两个斜率。
        a,b,c,d,e=A
        pts=[(x,y) for x in range(p) for y in range(p) if (y*y+a*x*y+c*y-x**3-b*x*x-d*x-e)%p==0 and (a*y-3*x*x-2*b*x-d)%p==0 and (2*y+a*x+c)%p==0]
        assert len(pts)==1
        x,y=pts[0]
        roots=sum((z*z+a*z-(3*x+b))%p==0 for z in range(p))
        assert roots in (0,2)
        return (f'I{n}',1,n if roots==2 else gcd(2,n))
    # 将唯一奇点移到原点；仅实现早期加性分支II、III、IV。
    a,b,c,d,e=A
    pts=[(x,y) for x in range(p) for y in range(p) if (y*y+a*x*y+c*y-x**3-b*x*x-d*x-e)%p==0 and (a*y-3*x*x-2*b*x-d)%p==0 and (2*y+a*x+c)%p==0]
    assert len(pts)==1
    x,y=pts[0]; B=change(A,1,x,0,y); a,b,c,d,e=B
    _,_,_,_,b6,b8=inv(B)
    assert c%p==d%p==e%p==0
    if vp(e,p)<2:return ('II',n,1)
    if vp(b8,p)<3:return ('III',n-1,2)
    if vp(b6,p)<3:
        roots=sum((z*z+(c//p)*z-e//(p*p))%p==0 for z in range(p))
        return ('IV',n-2,3 if roots==2 else 1)
    return None

def normalize_even(a,b):
    if b%2==0: return a,b
    if a%2==0: return -b,-a
    return -a,a+b

def frey_two_data(a,b):
    """闭式局部数据；包括Tamagawa数，参见主稿039。"""
    A,B=normalize_even(a,b)
    e=vp(B,2)
    assert A%2==1 and e>=1
    if e==1: return ('III',5,2)
    if A%4==1: return (f'I{2*e-4}*',4,2 if e==2 else 4)
    if e==2: return ('I1*',3,4 if (A%8,B%16) in ((7,4),(3,12)) else 2)
    if e==3: return ('III*',3,2)
    if e==4: return ('I0',0,1)
    n=2*e-8
    return (f'I{n}',1,n if A%8==7 else 2)

def frey_two_type(a,b):
    return frey_two_data(a,b)[:2]

def frey_two_tate_check(a,b):
    """直接计算终止辅助多项式；III*使用原文分类。"""
    A,B=normalize_even(a,b)
    e=vp(B,2)
    if e==1: return ('III',5,2)
    if A%4==1:
        a2,a4=B-A-1,-A*B
        assert a2%2==0 and a4%4==0
        if e==2:
            roots=sum((z**3+(a2//2)*z*z+(a4//4)*z)%2==0 for z in range(2))
            return ('I0*',4,1+roots)
        n=2*e-4
        assert vp(a2,2)==1 and vp(a4,2)==(n+4)//2
        roots=sum(((a2//2)*z*z+(a4//2**e)*z)%2==0 for z in range(2))
        return (f'I{n}*',4,4 if roots==2 else 2)
    if e==2:
        _,a2,a3,a4,a6=change((0,B-A,0,-A*B,0),1,2,1,2)
        assert vp(a2,2)==1 and vp(a3,2)==2 and vp(a4,2)>=3 and vp(a6,2)>=4
        roots=sum((z*z+(a3//4)*z-a6//16)%2==0 for z in range(2))
        return ('I1*',3,4 if roots==2 else 2)
    if e==3: return ('III*',3,2)
    if e==4: return ('I0',0,1)
    roots=sum((z*z+z-(B-A-1)//4)%2==0 for z in range(2))
    n=2*e-8
    return (f'I{n}',1,n if roots==2 else 2)

def frey_odd_data(a,b,p):
    if a*b*(a+b)%p: return ('I0',0,1)
    n=2*vp(a*b*(a+b),p)
    u=b if a%p==0 else -a if b%p==0 else a
    symbol=pow(u%p,(p-1)//2,p)
    assert symbol in (1,p-1)
    return (f'I{n}',1,n if symbol==1 else 2)

def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n

def compute(a,b):
    c=a+b; assert gcd(a,b)==1 and a*b*c!=0
    A=(0,b-a,0,-a*b,0); c4,c6,D,*_=inv(A)
    B,scaled=minimal2(A); I=inv(B); d=I[2]
    assert scaled == scale2_criterion(a,b)
    assert d == D // (2**12 if scaled else 1)
    local={p:frey_odd_data(a,b,p) for p in factors(abs(d)) if p!=2}
    local[2]=frey_two_data(a,b)
    assert local[2]==frey_two_tate_check(a,b)
    for p,value in local.items():
        if p<=100: # 旧算法逐点枚举，限制为小素数交叉检查
            early=early_tate(B,p)
            if early is not None:
                assert early==value, (a,b,p,early,value)
    N=prod(p**v[1] for p,v in local.items())
    assert all(v[2] is not None for v in local.values())
    return dict(a=a,b=b,c=c,model=B,scaled=scaled,c4=I[0],c6=I[1],D=d,local=local,N=N)

def audit_scale_residues():
    # 五条系数整性只依赖a,b模64；至少一个为奇数即可检查2处判别。
    count=scaled=0
    for a,b in product(range(64),repeat=2):
        if a%2==b%2==0:
            continue
        _, actual=minimal2((0,b-a,0,-a*b,0))
        assert actual == scale2_criterion(a,b), (a,b)
        count+=1
        scaled+=actual
    assert (count,scaled)==(3072,192)
    return {"residue_classes":count,"scaled_classes":scaled}

if __name__=='__main__':
    print(json.dumps(audit_scale_residues()))
    count=Counter()
    for c in range(2,81):
        for a in range(1,c):
            b=c-a
            if gcd(a,b)!=1:continue
            row=compute(a,b); count['curves']+=1; count['scaled']+=row['scaled']; count['full_conductor']+=row['N'] is not None
            count['p2_'+(row['local'][2][0] if row['local'][2] else 'unresolved')]+=1
            count['odd_local']+=len(row['local'])-1
            count['unknown_tamagawa']+=row['local'][2][2] is None
            count['p2_tamagawa_'+str(row['local'][2][2])]+=1
            if row['local'][2][0].endswith('*'):
                count['formerly_unknown_tamagawa_'+str(row['local'][2][2])]+=1
    print(json.dumps(dict(count),ensure_ascii=False))
    for a,b in [(1,1),(1,2),(1,3),(1,8),(3,16),(3,32),(-1,32)]:print(json.dumps(compute(a,b)))
