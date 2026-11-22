from pathlib import Path
import csv,json,re,collections,fitz,hashlib
O=Path('/mnt/data/riemann/Editorial_QC17_Publication_Layout'); C=O/'components';M=json.loads((O/'components_manifest.json').read_text())
N=0;E=0; part_rows=[]
for m in M:
 old=Path(m['source']).read_text().split('\\mainmatter',1)[1].split('\\end{document}',1)[0]
 if m['no']=='10':old=old.split(r'\chapter{前九辑全书校核记录}',1)[0]
 new=Path(m['tex']).read_text().split('\\mainmatter',1)[1].split('\\end{document}',1)[0]
 t1=re.findall(r'\\tag\{([^{}]+)\}',old);t2=re.findall(r'\\tag\{([^{}]+)\}',new)
 e1=re.findall(r'\\begin\{equation\*?\}.*?\\end\{equation\*?\}',old,re.S)
 e2=re.findall(r'\\begin\{equation\*?\}.*?\\end\{equation\*?\}',new,re.S)
 tagok=collections.Counter(t1)==collections.Counter(t2)
 envok=e1==e2
 assert tagok and envok,(m['no'],tagok,envok)
 N+=len(t1);E+=len(e1)
 part_rows.append([m['no'],m['title'],f"{m['orig_first']}–{m['orig_last']}",len(t1),len(e1),'通过','通过','正文编辑不改变已标注的公式'])
def exists(part,needle):
 s=(C/f'Part_{part:02d}_Editorial.tex').read_text()
 return needle in s
checks=[
 ('I.7',16,1,'theta 提升共轭线性',r'\overline{f(g)}', '保留复共轭；承接QC7已经完成的修正'),
 ('II.29',37,2,'有限格类求和',r'\overline{f(i)}', '输入函数含复共轭'),
 ('II.30',37,2,'theta 核积分',r'\overline{f(g)}', '输入函数含复共轭'),
 ('II.42',46,2,'质量递推阶乘幂',r'\left((r-1)!\left(\frac v\pi\right)^r\right)^f', '阶乘随同其余因子整体取f次幂'),
 ('(6.4)',46,2,'维数与阶乘抵消',r'\tag{6.4}', '原式正确形式未再含额外r^f；已于QC9核实'),
 ('III.37',67,4,'AM–GM 的必要条件',r'\nu_i\ge0', '非负性条件已保留'),
 ('III.167',119,7,'周期平均括号',r'm\bigl(h(a_t)-a_t\log\Omega_E\bigr)', 'm作用于整个括号'),
 ('III.224',135,8,'Gram 谱二阶矩阈值',r'\sqrt{e_0}\le\kappa/2', '保留平方根，非e0本身'),
 ('III.240',137,8,'目标格斜率中的词数',r'-\log|\WWW|-', '词数损失在分母修正括号外'),
 ('R5',142,8,'Bessel 衰减参数',r'r\ge1801', '须同权重间隔≥16r^19共同满足'),
 ('R5',142,8,'Bessel 权重间隔',r'16r^{19}', '不能用唯一性门槛120r³替代'),
 ('III.253',159,9,'辅助素数阈值',r'(\log Y_0)^2', '是log Y0平方，不是log log Y0'),
]
math=[]
for tag,pg,p,focus,needle,rationale in checks:
 ok=exists(p,needle)
 math.append([f'英文原稿第{pg}页',tag,focus,needle,'公式原位保留' if ok else '原位缺失',rationale,'抽查项通过；非全定理认证' if ok else '需立即核查'])
 assert ok,(tag,needle)
with (O/'QC17_数学公式专项复核表.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['原文页码','编号','核验对象','关键LaTeX片段','修订后保留情况','数学检查要点','验收结论']);w.writerows(math)
with (O/'QC17_显式公式逐辑保留检查.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['分辑','内容','英文原稿页码','显式tag数量','equation块数量','标签集合一致','公式环境逐字一致','范围']);w.writerows(part_rows)
book=next(O.glob('*统一排版阅读版_*.pdf'));d=fitz.open(book); full='\n'.join(p.get_text() for p in d)
draft=['工作稿','草稿','本轮','本辑','本稿','待补','后续逐段翻译','QC11','QC7']
draft_counts={t:full.count(t) for t in draft}
logwarnings={p.stem:len(re.findall(r'Overfull \\hbox',p.read_text(errors='replace'))) for p in (O/'logs').glob('P*.log')}
assert all(n==0 for n in logwarnings.values())
assert all(n==0 for n in draft_counts.values()),draft_counts
assert len(d)==178 and len(d.get_toc())==75
review=[
 ['封面','已完成','LaTeX+TikZ矢量封面，已审阅渲染图','视觉复核通过'],
 ['目录及页码','已完成','7页前置内容，178页合订本，75个书签；首次目录偏差已修订','结构与抽样页码通过'],
 ['术语一致性','部分通过','已执行受控术语词典；提供25项统一术语表，尚未人工逐词复核每个专业术语','仍需全术语人审'],
 ['草稿类语言','限定范围通过','阅读版无工作稿、草稿、本轮、本辑、本稿、待补、QC7、QC11字样；保留必要证明依赖说明','关键词扫描通过；非全语义人工审核'],
 ['边框内文字','已完成','49个提示框统一深色标题底、白字、正文正常字号与3mm内边距；无tiny/scriptsize/footnotesize','自动扫描与代表页目视通过'],
 ['公式与标签','已完成','380个显式tag与原版一致；已列equation环境逐式文本对照','符号内容保留通过；并非新独立证明'],
 ['LaTeX编译','已完成','十辑与7页封面编译成功；无Overfull hbox及Missing character','日志检查通过'],
 ['数学推导全书正确','未认证','本次为排版、术语与既有勘误保留检查；深层数论与Lean依赖仍未独立闭包','不满足最终数学出版认证'],
 ['全文内容错误清零','未认证','正文为详细译注，不是英文164页原稿逐句全译，未逐字证明全部条目无误','不能声明清零'],
 ['表格与边框','部分通过','提示框统一；抽样表格排版无溢出，仍需整书打印校样人工审阅','样本通过'],
 ['TikZ图形','已完成','仅装饰性封面几何图；无实质数学图形被更改','编译与封面视觉通过'],
 ['正式定稿条件','未达成','需补齐全译覆盖（若定位为全译），再开展完整数学证明与版式终审','交付为编校阅读版']
]
with (O/'QC17_终检验收清单.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['检查项','状态','核查依据','结果']);w.writerows(review)
stat={'reader_pages':len(d),'bookmarks':len(d.get_toc()),'source_english_pages':164,'parts':10,'formula_tags':N,'equation_envs':E,'spot_formulas':len(math),'modification_records':sum(1 for l in csv.reader(open(O/'QC17_正文用语与版式修改闭环.csv',encoding='utf-8-sig')))-1,'draft_counts':draft_counts,'overfull':logwarnings,'box_count':49}
(O/'QC17_验证统计.json').write_text(json.dumps(stat,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(stat,ensure_ascii=False,indent=2))
