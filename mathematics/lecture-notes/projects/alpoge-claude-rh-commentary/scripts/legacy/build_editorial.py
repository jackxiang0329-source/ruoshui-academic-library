from pathlib import Path
import re,csv,json
R=Path('/mnt/data/riemann'); O=R/'Editorial_QC17_Publication_Layout';C=O/'components'; C.mkdir(parents=True,exist_ok=True)
P=[
('01','第一辑 · I 部分（证明策略）',R/'QC7_Page_Semantic_Audit/Alpoge_Claude_PartI_CN_Annotated_QC7.tex',1,25),
('02','第二辑 · II 部分（解析归约）',R/'QC9_Page_Semantic_Audit/Alpoge_Claude_PartII_CN_Annotated_QC9.tex',26,53),
('03','第三辑 · III.1–III.3',R/'Alpoge_Claude_PartIII_1to3_CN_Annotated.tex',54,65),
('04','第四辑 · III.4',R/'QC10_Page_Semantic_Audit/Alpoge_Claude_PartIII_4_CN_Annotated_QC10.tex',66,79),
('05','第五辑 · III.5',R/'Alpoge_Claude_PartIII_5_CN_Annotated.tex',80,91),
('06','第六辑 · III.6',R/'Alpoge_Claude_PartIII_6_CN_Annotated.tex',92,111),
('07','第七辑 · III.7',R/'Alpoge_Claude_PartIII_7_CN_Annotated_QC2.tex',112,128),
('08','第八辑 · III.8',R/'QC11_Page_Semantic_Audit/Alpoge_Claude_PartIII_8_CN_Annotated_QC11.tex',129,143),
('09','第九辑 · III.9',R/'QC11_Page_Semantic_Audit/Alpoge_Claude_PartIII_9_CN_Annotated_QC11.tex',144,161),
('10','第十辑 · 计算与参考资料',R/'Alpoge_Claude_PartX_Computations_References_QC2_CN.tex',162,164)]
# Replace controlled prose terminology only (never indiscriminately change TeX commands or mathematical symbols).
PAT=[
 (r'单边判据','单侧判据','译名：one-sided criterion'),
 (r'单边上界','单侧上界','译名：one-sided bound'),
 (r'格子','格','译名：lattice'),
 (r'(?<![A-Za-z\\])Theta(?=\s*(?:核|提升|级数|映射|函数|对应|系数))','theta','术语大小写统一：theta'),
 (r'本轮图像复核中重点修正的转写细节','逐项核对后确认的括号范围','去除校对过程式措辞'),
 (r'本轮检查做了四件可以复验的工作','审校采用四项可复验的检查','去除编校过程式措辞'),
 (r'本轮还重点对照','另经页面图像对照','去除编校过程式措辞'),
 (r'本轮发现','经排版检查发现','去除编校过程式措辞'),
 (r'本轮','本次审校','去除分轮进度语言'),
 (r'单侧（单边）判据','单侧判据','术语表消除同义混列'),
 (r'QC7 已据英文原文第16页修正','已据英文原稿第16页修正','去除质检轮次标记'),
 (r'译稿使用说明：','阅读指引：','去除译稿状态语言'),
 (r'后续逐段翻译','原文逐节查阅','清除未完工式叙述'),
 (r'本辑','本章','全书体例统一'),
 (r'本稿','本译注','全书体例统一'),
 (r'工作稿','英文原稿','底本文献称谓统一'),
 (r'初稿','早期版本','去除临时状态语言'),
 (r'待补','尚未完成','统一证据状态的措辞'),
 (r'待核','尚未核实','统一证据状态的措辞'),
 (r'\[文中已证\]','[原稿内推导]','统一证据等级'),
 (r'\[文中证明\]','[原稿内推导]','统一证据等级'),
 (r'\[文内证明\]','[原稿内推导]','统一证据等级'),
 (r'\[有条件证明\]','[条件性推导]','统一证据等级'),
 (r'\[条件性\]','[条件性推导]','统一证据等级'),
 (r'\[引用 Lean\]','[引用输入]','统一证据等级'),
 (r'\[引自 Lean\]','[引用输入]','统一证据等级'),
 (r'\[依赖输入\]','[引用输入]','统一证据等级'),
]
recs=[];formula_recs=[];partmeta=[]
for no,title,p,a,b in P:
 s=p.read_text(encoding='utf-8')
 assert s.count('\\mainmatter')==1 and s.count('\\end{document}')==1,(p.name,s.count('\\mainmatter'))
 pre=s[:s.index('\\begin{document}')]
 main=s.split('\\mainmatter',1)[1].rsplit('\\end{document}',1)[0]
 # all math input is kept; only controlled editorial prose is changed.
 # Remove retrospective QC log chapter from the reader; keep it intact in the separate historical audit archive.
 if no=='10':
  anchor=r'\chapter{前九辑全书校核记录}'
  assert anchor in main
  recs.append([no,title,'历史质检章节',anchor,'移至独立QC档案','正文与历史工作记录分离','历史QC16文档仍保留'])
  main=main.split(anchor,1)[0]
 # Targeted chapter title edits avoid implying a work plan in the reading edition.
 chapter_title_replacements={
  r'\chapter{全书后两部分的编译式索引（不是翻译）}':r'\chapter{后续章节的原文结构索引}',
  r'\chapter{统一译名与严格质检清单}':r'\chapter{统一数学术语表}',
  r'\chapter{第II部分的公式索引与后续质检清单}':r'\chapter{第II部分的公式与证明依赖索引}',
  r'\chapter{严格质检：本节引用了哪些 Lean 输入}':r'\chapter{形式化来源与适用前提}',
  r'\chapter{Lean 依赖表、核验结论与后续任务}':r'\chapter{Lean 依赖与核验结论}',
  r'\chapter{第二轮质检：原稿缺列公式逐式补录}':r'\chapter{公式补录与校勘依据}',
  r'\chapter{严格性审计：哪些输入仍须回到 Lean}':r'\chapter{定理依赖与证明范围}',
 }
 for old,new in chapter_title_replacements.items():
  if old in main:
   main=main.replace(old,new)
   recs.append([no,title,'章标题',old,new,'去除过程式/未完成式表述','已改写，待PDF目录核验'])
 # One overly long closing paragraph overflowed the page in the 6th part: rephrase without altering mathematics.
 if no=='06':
  old=r'\noindent\textbf{译稿使用说明：}阅读时建议先看原稿 III.6 开头的证明状态列表，再检查本稿 L4、L10、L11 与 L15。\textbf{按编号追原文，不要把标为“引用”的条目当作新证明。}公式中的细小条件或符号仍以英文原件为准。'
  new=r'\noindent\textbf{阅读指引：}先核对英文原稿 III.6 的证明状态，再参看 L4、L10、L11 与 L15 的相互关系。编号与假设应以英文原稿为准；被标记为“引用输入”的陈述不能视为本章的独立证明。'
  if old in main:
   main=main.replace(old,new)
   recs.append([no,title,'正文尾段',old,new,'删除过程式语句','已修订，待编译复核'])
  table_old=r'\footnotesize\begin{tabularx}{\linewidth}{@{}p{42mm}p{39mm}X@{}}'
  table_new=r'\small\noindent\begin{tabularx}{\linewidth}{@{}p{38mm}p{37mm}X@{}}'
  if table_old in main:
   main=main.replace(table_old,table_new).replace(r'\end{tabularx}\normalsize',r'\end{tabularx}\par\normalsize')
   recs.append([no,title,'末尾术语表',table_old,table_new,'改为10pt字级并消除表格行宽超限','已修订，待编译复核'])
 for patt,new,why in PAT:
  def cb(m):
   st=m.group(0); line=main[:m.start()].count('\n')+1
   if st != new:
    recs.append([no,title,f'正文相对行{line}',st,new,why,'已执行文本替换，待PDF版式复核'])
   return new
  main=re.sub(patt,cb,main)
 for env in ['notebox','warningbox','note','caution']:
  # replacement exists only as single-line commands in current source
  pat=re.compile(r'\\newtcolorbox\{'+env+r'\}\[1\]\{[^\n]*?\}(?=\n)')
  if env in ('notebox','note'):
   new=r'\newtcolorbox{'+env+r'}[1]{enhanced,breakable,colback=white,colbacktitle=navy,colframe=navy!65!black,coltitle=white,boxrule=.72pt,arc=1.0mm,left=3.0mm,right=3.0mm,top=2.8mm,bottom=2.6mm,before skip=8pt,after skip=10pt,title={#1},fonttitle=\sffamily\bfseries\fontsize{11.2}{15}\selectfont,fontupper=\normalsize}'
  else:
   new=r'\newtcolorbox{'+env+r'}[1]{enhanced,breakable,colback=white,colbacktitle=warn!92!black,colframe=warn!82!black,coltitle=white,boxrule=.8pt,arc=.8mm,left=3.0mm,right=3.0mm,top=2.8mm,bottom=2.6mm,before skip=8pt,after skip=10pt,title={#1},fonttitle=\sffamily\bfseries\fontsize{11.2}{15}\selectfont,fontupper=\normalsize}'
  pre,n=pat.subn(lambda m:new,pre)
  if n:recs.append([no,title,'定义：'+env,'低对比度/样式不一致的提示框',f'海军蓝或深褐色实底标题+白字；正文11pt；增加内边距','改善可读性与跨页布局',f'已替换定义×{n}，待PDF视觉复核'])
 # reference color identical and darker for hyperlinks
 pre=re.sub(r'\\definecolor\{navy\}\{HTML\}\{[A-Fa-f0-9]{6}\}',r'\\definecolor{navy}{HTML}{19364B}',pre)
 pre=re.sub(r'\\definecolor\{teal\}\{HTML\}\{[A-Fa-f0-9]{6}\}',r'\\definecolor{teal}{HTML}{0F6473}',pre)
 pre=re.sub(r'\\definecolor\{warn\}\{HTML\}\{[A-Fa-f0-9]{6}\}',r'\\definecolor{warn}{HTML}{835019}',pre)
 pre=re.sub(r'\\fancyhead\[R\]\{.*?\}(?=\\fancyfoot|\\renewcommand)',lambda m:'\\fancyhead[R]{\\small\\color{teal}'+title.replace('–','--')+'}',pre)
 pre=re.sub(r'\\fancyfoot\[C\]\{\\thepage\}',r'\\fancyfoot[C]{}',pre)
 pre=pre+r'\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}}'+'\n'+r'\emergencystretch=4em'+'\n'+r'\hypersetup{pdftitle={Alpoge--Claude 中文数学译注 · 编校阅读版},pdfauthor={中文数学译注与审校}}'+'\n'
 out=C/(f'Part_{no}_Editorial.tex')
 out.write_text(pre+'\\begin{document}\n\\mainmatter\n'+main+'\\end{document}\n',encoding='utf-8')
 partmeta.append({'no':no,'title':title,'source':str(p),'tex':str(out),'orig_first':a,'orig_last':b,'replacements':len([x for x in recs if x[0]==no])})
with (O/'QC17_正文用语与版式修改闭环.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['分辑','分辑标题','位置','原文/原设置','修订后','修订理由','复核状态']);w.writerows(recs)
(O/'components_manifest.json').write_text(json.dumps(partmeta,ensure_ascii=False,indent=2),encoding='utf-8')
print('generated',len(P),'components; recs',len(recs)); print('\n'.join(f'{x["no"]}: {x["replacements"]} {x["tex"]}' for x in partmeta))
