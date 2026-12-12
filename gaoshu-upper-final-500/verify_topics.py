#!/usr/bin/env python3
"""每题主考点登记及近似题候选筛查；不把文字不同等同于数学语义不同。"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations
import argparse, re, unicodedata, csv, io
from assemble import SPECS
ROOT = Path(__file__).resolve().parent
# 第十八至二十二轮新标准编者初评：选择具有非例行构造、严格锐界/反例或多层推理的题目。
# 旧版“压轴”标签不自动等价于竞赛级；所有未复评项保持待复评。
COMPETITION = {
    'PD030':'构造两半轴互逆分支，区分对合与二阶可导性',
    'PD033':'积分一致差商、端点均值和原函数反推普通导数',
    'PD080':'利用两次分部积分构造全参数指数矩非负反例',
    'JS026':'由二阶密切条件消元并完成全实参数分类',
    'JS075':'阻尼参数求导及统一尾项控制、条件收敛证明',
    'JS097':'消去指数增长模态、构造积分解及无穷远边界验收',
    'PD026':'利用乘积导数极限排除双侧对数发散并补定义',
    'ZM024':'先固定伸缩参数夹逼导数再取参数极限，附反例',
    'ZM065':'积分约束微分化为离散代数分支，连通性排除切换',
    'ZM092':'圆盘与正方形交集分段截面及临界角计算',
    'TK021':'对移动最优点作全候选统一余项控制，配方上下夹逼确定二阶极限',
    'PD007':'最小不动点与交换性保持零集，两阶段单调迭代构造公共不动点',
    'PD091':'构造高增长峰与低速区交替的自治方程，以时间积分和逆函数证明全局反例',
    'ZM055':'中心积分平均不等式经仿射消去和严格二次扰动反证反推凸性',
    'ZM076':'利用双矩约束构造正交二次余量，精确范数及等号函数分类',
    'ZM081':'分部积分证明凸积分序，光滑正部逼近与尾积分变分公式证明逆向及严格等号',
    'XZ078':'质量守恒与阶梯比较给出锐下界，另构造连续逼近并证明不可达',
    'ZM028':'单侧上差商严格扰动与极值反证，处理孤立例外点',
    'ZM057':'正弦正权重两次分部积分导出临界长度、可解性与刚性',
    'ZM067':'固定核积分方程的微分化、混合边界条件与全参数逆向验证',
    'ZM050':'不假设导数连续而用极值构造证明介值性质，排除符号跳跃',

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
    'TK066':'在两个发散的单项之间先做有限截断相消，再用指数夹逼建立精确积分',
    'XZ017':'在最大值点的单侧或双侧邻域构造统一正长度下界，证明高次根极限',
    'XZ058':'不求非初等原函数，利用倒数变换与链式法则构造全局恒等式',
    'XZ080':'积分平方恒等式推出局部刚性并由介值定理排除非恒定拼接解',
    'PD093':'能量积分和指数变量线性化，证明最大区间及双端爆破',
    'PD099':'构造零均值但加权均值严格正的周期系数，反驳周期解存在性',
    'JS021':'用三角坐标构造任意阶导数并建立全阶归纳闭式',
    'ZM001':'尾部上下确界、跨越点构造与反向网格实现，完整刻画子列极限集合',
    'ZM004':'比值误差经对数累加确定增长指数，构造不能确定乘法常数的反例',
    'ZM080':'从积分恒等式先反推出可导性，再证明仿射刚性与逆命题',
    'ZM089':'二进尺度夹逼、尾积分必要条件及逆命题反例，完整判敛等价',
    'ZM098':'在不假设局部唯一性的情形下确定零集及两端分支，证明全部全局解无遗漏',
    'ZM010':'由相邻差渐近逆推尾和渐近，需控制无穷尾和及符号误差',
    'ZM011':'对任意实变量拆分整数步与紧区间起点，严控平移误差而非仅在整数点求极限',
    'ZM012':'局部有界性经整数伸缩推出连续性，再由有理稠密性证明加性刚性',
    'ZM014':'先证明连续自反映射单射及严格单调，再完整分类不动点',
    'ZM019':'步长整数倒数的充分必要性及针对所有其他步长的周期反例',
    'ZM022':'倍增差商的反推需构造二进望远镜并统一控制全部尺度的误差',
    'ZM029':'高重端点零点保留、多次罗尔归纳和多项式次数精确确定内部单根',
    'ZM036':'双端斜率约束导出三角形上界，排除不可导等号极形',
    'ZM047':'两次指数权函数匹配指定的二阶线性算子，构造广义罗尔点',
    'ZM071':'两次分部积分构造非负误差核，证明最佳常数及全部等号函数',
    'ZM072':'两点平方差恒等式与Lipschitz估计得到方差锐界，分析等号刚性',
    'ZM077':'周期有界原函数和分部积分证明条件收敛，周期绝对积分下界证明发散',
    'ZM091':'固定面积的旋转体积严格下界，并用显式连续折线族证明下确界不可达',
    'ZM097':'积分因子自伴化与非负能量恒等式证明变系数边值解唯一性',
    'TK017':'用隐式根方程变换为指数乘积界，控制对数误差并确定尺度',
    'XZ051':'以积分等号刚性排除上界可达性，再构造光滑逼近族',
    'PD076':'构造二次相位振荡函数，以截断分部积分及周期小区间下界证明两个相反敛散结论',
    'JS035':'利用严格凸性消去非对称路径参数，再比较约束极值与直达时间，完整处理临界距离',
    'JS072':'参数求导、半角有理化、倒数对偶及奇点截断控制共同给出全参数公式',
    'ZM008':'从全局平均构造同阶滑动平均，并以慢变误差反推原数列收敛',
    'ZM013':'构造零端点差函数，利用最大值点非线性迭代与连续性证明刚性',
    'ZM023':'仅假设零点二阶导数，先由一阶导数函数方程推出全轴二阶可导，再完成解分类',
    'ZM025':'倒数凹性变换给出有限区间端点锐界，并由反射推出全局刚性',
    'ZM027':'由平方二阶信息控制阶数，以立方三阶信息消除符号不定并反推原函数可导',
    'ZM044':'构造双侧不同辅助函数，分别利用零点渐近与远端取值证明最佳常数',
    'ZM058':'自行构造分段四次积分核，四次分部积分利用中点跳量得精确误差及锐常数',
    'ZM061':'最低指数因子消元、罗尔递推及达到根数界的显式构造',
    'ZM083':'构造集中多项式权函数，以指数尺度比较反证无限矩刚性',
    'ZM084':'奇异端点截断、积分柯西、等号排除及显式光滑逼近证明锐性',
    'ZM099':'以正弦测试函数及两次分部积分比较零点间隔，处理严格条件与锐性',
    'ZM100':'倒数变换给出严格爆破界，结合单调性及局部延拓排除有限端点值',
    'PD017':'构造对数的对数尺度上振荡的数列，控制相邻与倍增比值并以双指数子列否定收敛',
    'ZM003':'两次不同尺度的尾和夹逼推出离散凸可和数列的二阶尾差，幂次反例证明锐性',
    'ZM026':'双尺度递归展开与二项式收缩估计，同时构造临界分数幂连续解',
    'ZM031':'利用全整数次正反迭代的次序约束，证明逆函数平均方程的平移刚性',
    'ZM082':'两层最优不等式、等号传播与保持连续性的阶跃逼近',
    'ZM088':'从反常积分柯西条件反推点值衰减，并构造可和面积的非一致连续尖峰族',
    'ZM090':'分段截断与符号连续正则化构造反常积分发散乘子',
    'ZM094':'由弧长约束的点态向量支撑不等式建立全局面积最优及圆弧唯一性',
    'ZM095':'固定面积与限高约束下的加权重排，保持面积的连续逼近并证明不可达性',
    'ZM096':'行列式恒等式、单零点与端点符号、比值单调性共同证明交错零点定理',
    'PD074':'分部积分把全称命题化为权导数符号条件，利用局部多项式凸起证明必要性',
    'PD081':'在零均值与单位二次积分两个约束下构造显式归一化多项式，证明最大点值可任意大',
    'PD027':'构造全轴角速度积分并用旋转不变量证明角函数提升，处理反正切主值失效',
    'ZM009':'固定块长的带余除法与次可加估计，含负无穷的完整极限分类',
    'ZM016':'二次修正构造双向中点凸函数，二进逼近传递并证明锐性',
    'ZM049':'构造端点延拓的割线斜率，以端点导数符号排除极值在边界',
    'ZM054':'选择最左最大点构造非对称两端点，反证固定权重凸性推出全权重凸性',
    'ZM086':'双矩约束下构造截断仿射候选，平方差证最优唯一并完整分类临界参数',

    'XZ003':'双重端点尺度展开及移动尾段一致控制，严格证明浓缩积分极限',
    'XZ054':'端点导数界产生折线障碍，光滑归一化逼近证明锐下界及不可达',
    'XZ084':'旋转截面重叠的三段分类，外部轴及内部轴全局比较',
    'XZ096':'二阶降阶后的正负参数完全分类及双端爆破排除全局存在',
    'ZM051':'倒数平方根凸性构造，局部二阶展开反推三阶微分条件并确定等号',
    'ZM060':'构造消除未知二阶初值的权函数，积分锐估计及全部等号函数',
    'PD098':'构造负均值连续周期强迫，利用局部反正切长度屏障排除任何有限解',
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
    lines=['题号1\t题号2\t字符三元组相似度（非语义判定）']+[f'{i}\t{j}\t{s:.3f}' for s,i,j in candidates]; near='\n'.join(lines)+'\n'; qpath=ROOT/'audit'/'topic-similarity-27.tsv'
    if args.check: assert qpath.read_text(encoding='utf-8')==near,'候选清单过期'
    else:qpath.write_text(near,encoding='utf-8')
    print('500/500 个主考点标签互异；规范化题干完全重复 0 组；待语义复核候选',len(candidates),'组')
    print('难度标签：',dict(Counter(r[2] for r in items)))
    print('竞赛级编者初审：',len(COMPETITION),'题；不自动认定其余旧压轴为竞赛级。')
if __name__=='__main__':main()
