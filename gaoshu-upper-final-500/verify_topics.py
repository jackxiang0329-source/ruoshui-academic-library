#!/usr/bin/env python3
"""每题主考点登记及近似题候选筛查；不把文字不同等同于数学语义不同。"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations
import argparse, re, unicodedata, csv, io
from assemble import SPECS
ROOT = Path(__file__).resolve().parent
# 第十八轮新标准初评：选择具有非例行构造、严格锐界/反例或多层推理的题目。
# 旧版“压轴”标签不自动等价于竞赛级；所有未复评项保持待复评。
COMPETITION = {
    'TK060':'倒数代换后检验两个半轴常数与零点导数',
    'JS038':'三点极端误差给出全局下界和唯一最优逼近',
    'JS068':'局部一致差商、参数积分求导与精确消元',
    'XZ070':'端点局部展开和积分余项的严格尺度估计',
    'XZ075':'瑕积分对称及倍角缩放构造闭合方程',
    'PD044':'构造二阶连续但导数无限振荡的严格极小反例',
    'ZM002':'双数列单调夹逼及误差二次渐近系数',
    'ZM006':'以整数近似相位构造全部子列极限',
    'ZM017':'抽屉原理导出任意小周期并用连续性证明刚性',
    'ZM020':'尺度估计、平方子列插值判敛及弱化反例',
    'ZM033':'双重端点零值和四次罗尔定理构造插值余项',
    'ZM048':'两次指数因子构造证明全局比较及等号传播',
    'ZM052':'惩罚函数将无界区间的上确界转化为可达极值',
    'ZM053':'两侧泰勒误差合并及步长优化',
    'ZM056':'以全局非负性约束泰勒二次上界并给出锐常数',
    'ZM074':'对数切线归一化和倒数对偶，证明双侧及等号',
    'ZM075':'中点误差锐界、不可达性及光滑逼近构造',
    'ZM079':'奇异权重平方恒等式、截断边界与锐常数等号',
}

def normalize(s):
    s=unicodedata.normalize('NFKC',s)
    s=re.sub(r'\\(?:displaystyle|textstyle|left|right|quad|blank|mathrm|lvert|rvert|hfill)\b','',s)
    s=re.sub(r'[{}$。．，、？?=（），：:\s]','',s)
    return re.sub(r'求证|证明|计算|求|等于|的值为|的值是|下列|正确的是|若|设|函数','',s)

def rows():
    records=[]
    for filename,prefix,quotas,qpat,apat in SPECS:
        s=(ROOT/filename).read_text(encoding='utf-8')
        starts=list(re.finditer(r'(?m)^\\chapter\{[^{}\n]+\}',s)); assert len(starts)==2
        q=s[starts[0].start():starts[1].start()]; a=s[starts[1].start():s.index(r'\end{document}')]
        if prefix=='TK':
            questions=dict(re.findall(r'(?m)^\\qitem\{(\d{3})\}\{(.*)\}$',q))
        elif prefix=='XZ':
            questions=dict(re.findall(r'\\subsection\*\{XZ(\d{3})\}\n([^\n]+)',q))
        else:
            questions=dict(re.findall(r'\\textbf\{'+prefix+r'(\d{3})\}\\quad ([\s\S]*?)\\par\\medskip',q))
        assert len(questions)==100,(filename,len(questions))
        sections=re.split(r'(?m)^\\section\{([^{}\n]+)\}',a)
        for ch,body in zip(sections[1::2],sections[2::2]):
            pattern=r'\\aitem\{(\d{3})\}\{([^{}]+)\}\{([^{}]+)\}' if prefix=='TK' else r'\\textbf\{'+prefix+r'(\d{3})(?:：[^{}]+)?\}\\quad (基础|中等综合|较难综合|压轴)\\quad\\textit\{([^{}]+)\}'
            for n,level,tag in re.findall(pattern,body):
                id=prefix+n
                if id in COMPETITION: assert level=='压轴',id
                records.append((id,ch,level,tag,'竞赛级编者初审' if id in COMPETITION else '待竞赛标准逐题复评' if level=='压轴' else '非竞赛压轴',COMPETITION.get(id,''),questions[n]))
    assert len(records)==500 and len({r[0] for r in records})==500
    assert len({r[3] for r in records})==500,'主考点标签有重复'
    assert set(COMPETITION)<= {r[0] for r in records}
    return records

def tsv(items):
    out=io.StringIO(); writer=csv.writer(out,delimiter='\t',lineterminator='\n');writer.writerow(['题号','知识模块','难度标签','主考点','竞赛级复评状态','初审依据']);writer.writerows(r[:6] for r in items);return out.getvalue()

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--check',action='store_true');args=ap.parse_args()
    items=rows(); data=tsv(items); path=ROOT/'topic-register.tsv'
    if args.check: assert path.read_text(encoding='utf-8')==data,'主考点登记表过期'
    else:path.write_text(data,encoding='utf-8')
    normalized=defaultdict(list)
    for r in items: normalized[normalize(r[6])].append(r[0])
    repeats=[v for v in normalized.values() if len(v)>1]
    assert not repeats, f'规范化题干重复：{repeats}'
    trigrams=[]
    for r in items:
        s=normalize(r[6]);trigrams.append((r[0],{s[i:i+3] for i in range(len(s)-2)}))
    candidates=[]
    for (i,a),(j,b) in combinations(trigrams,2):
        score=len(a&b)/max(1,len(a|b))
        if score>=0.55:candidates.append((score,i,j))
    candidates.sort(key=lambda r:(-r[0],r[1],r[2]))
    lines=['题号1\t题号2\t字符三元组相似度（非语义判定）']+[f'{i}\t{j}\t{s:.3f}' for s,i,j in candidates]; near='\n'.join(lines)+'\n'; qpath=ROOT/'audit'/'topic-similarity-18.tsv'
    if args.check: assert qpath.read_text(encoding='utf-8')==near,'候选清单过期'
    else:qpath.write_text(near,encoding='utf-8')
    print('500/500 个主考点标签互异；规范化题干完全重复 0 组；待语义复核候选',len(candidates),'组')
    print('难度标签：',dict(Counter(r[2] for r in items)))
    print('竞赛级编者初审：',len(COMPETITION),'题；不自动认定其余旧压轴为竞赛级。')
if __name__=='__main__':main()
