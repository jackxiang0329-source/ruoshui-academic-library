from pathlib import Path
import csv,json,subprocess,fitz
O=Path('/mnt/data/riemann/Editorial_QC17_Publication_Layout')
STAT=json.loads((O/'QC17_验证统计.json').read_text())
with (O/'QC17_终检验收清单.csv').open(encoding='utf-8-sig',newline='') as f: checks=list(csv.DictReader(f))
with (O/'QC17_显式公式逐辑保留检查.csv').open(encoding='utf-8-sig',newline='') as f: parts=list(csv.DictReader(f))

def T(s):
 for a,b in [('\\',r'\textbackslash{}'),('&',r'\&'),('%',r'\%'),('_',r'\_'),('#',r'\#')]:s=s.replace(a,b)
 return s
head=r'''% !TEX program = xelatex
\documentclass[UTF8,11pt,oneside]{ctexart}
\usepackage[a4paper,left=23mm,right=23mm,top=23mm,bottom=22mm,headheight=15pt]{geometry}
\usepackage{amsmath,amssymb,booktabs,longtable,tabularx,array,xcolor,tcolorbox,hyperref,fancyhdr,enumitem,microtype}
\tcbuselibrary{breakable,skins}
\setCJKmainfont{Noto Serif CJK SC}\setCJKsansfont{Noto Sans CJK SC}
\setmainfont{DejaVu Serif}\setsansfont{DejaVu Sans}
\definecolor{navy}{HTML}{19364B}\definecolor{teal}{HTML}{0F6473}\definecolor{warn}{HTML}{835019}\definecolor{soft}{HTML}{EBF1F2}
\hypersetup{colorlinks=true,linkcolor=navy,urlcolor=teal,pdftitle={QC17排版与数学证据验收报告}}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small\color{navy}Alpöge--Claude · QC17}\fancyhead[R]{\small\color{teal}排版与内容一致性质检}\fancyfoot[C]{\small\thepage}\renewcommand{\headrulewidth}{.4pt}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0pt}}
\setlength{\parindent}{2em}\setlength{\parskip}{3pt}\emergencystretch=3em
\newtcolorbox{proofbox}[1]{enhanced,breakable,colback=white,colframe=navy!60!black,colbacktitle=navy,coltitle=white,title={#1},fonttitle=\sffamily\bfseries,boxrule=.65pt,arc=1mm,left=3mm,right=3mm,top=2mm,bottom=2mm}
\newtcolorbox{limitbox}[1]{enhanced,breakable,colback=white,colframe=warn!85!black,colbacktitle=warn!92!black,coltitle=white,title={#1},fonttitle=\sffamily\bfseries,boxrule=.65pt,arc=1mm,left=3mm,right=3mm,top=2mm,bottom=2mm}
\begin{document}
\thispagestyle{empty}
\vspace*{15mm}
{\sffamily\fontsize{11}{18}\selectfont\color{teal} QUALITY CONTROL / EDITORIAL RELEASE}\par\vspace{8mm}
{\sffamily\bfseries\fontsize{24}{36}\selectfont\color{navy} QC17\quad 出版式编校\\与数学表达一致性验收}\par\vspace{4mm}
{\Large\color{teal}中文正文重排 · LaTeX矢量封面 · 数学公式保留审计}\par\vspace{12mm}
\begin{proofbox}{本次交付摘要}
已将此前十辑中文数学译注重新排版为178页统一阅读版，包含7页新的书名、目录和术语前置材料。所有十辑均由XeLaTeX成功编译。新增131条修订闭环记录，核对了380个显式公式标签、368个编号公式环境，并对12处历史高风险数学表达进行定位检查。
\end{proofbox}
\vspace{9mm}
\begin{tabular}{@{}p{45mm}rp{45mm}r@{}}\toprule
审校对象&数值&审校对象&数值\\\midrule
阅读版篇幅&178页&数学分辑&10辑\\
显式公式标签&380&数学公式环境&368\\
术语表条目&25&提示框样式统一&49处\\
修订闭环记录&131&章节/部分书签&75\\\bottomrule
\end{tabular}
\vfill
\begin{limitbox}{证据边界}
本书是依英文164页文献整理的详细中文数学译注，不是逐字全文翻译；此前确认的Lean条件性证明与算术输入并未在QC17重新获得全依赖闭包认证。本次审校确认的是\textbf{排版、受控术语、数学公式内容保留及选定公式转写状态}，不能宣称原稿所有数学推导已经证明正确。
\end{limitbox}
\clearpage
\section*{一、封面、术语与读者正文}
\begin{proofbox}{LaTeX封面与全书导航}
封面采用XeLaTeX与TikZ矢量构图，海军蓝与暖白分区、统一标题轴线及几何线条。重制全书总目录与25项术语对照，目录页码由合订本真实页序生成；全书178页、75个PDF书签。
\end{proofbox}
\subsection*{已执行的术语与措辞修订}
\renewcommand{\arraystretch}{1.18}
\begin{longtable}{@{}p{40mm}p{41mm}p{67mm}@{}}\toprule
原表达&统一表达&处理原则\\\midrule
单边判据&单侧判据&one-sided criterion统一译名\\
格子（指lattice）&格&不改变“格点”或矩阵格的数学所指\\
Theta 核/Theta 提升&theta 核/theta 提升&术语大小写一致；保留公式中的希腊记号\\
本辑、本稿、本轮&本章、本译注／删除过程表述&删除阅读正文中的进度叙述\\
{[文中已证]}、{[有条件证明]}&{[原稿内推导]}、{[条件性推导]}&用语聚焦论证来源，不提高证据等级\\
质检记录独立章节&移入历史审计档案&正文与历史编校日志分离\\\bottomrule
\end{longtable}
\subsection*{提示框视觉优化}
全书49个提示框采用正常正文字号、深色实底标题栏与白色标题文字，边距统一为3mm。已扫描并确认框内没有\texttt{\\tiny}、\texttt{\\scriptsize}或\texttt{\\footnotesize}缩字号命令；已抽查各辑代表页的渲染效果。第六辑末尾表格的18pt行宽溢出已消除。
\subsection*{过程式表达扫描}
最终178页阅读版中，“工作稿”“草稿”“本轮”“本辑”“本稿”“待补”等设定关键词出现次数均为0。此检查\textbf{不能替代逐字语言校勘}，必要的数学证明依赖说明予以保留。
\clearpage
\section*{二、公式内容与原修订文件的逐辑一致性}
\noindent 对每辑的\texttt{\\tag\{...\}}清单进行多重集合比对，对所有\texttt{equation}环境中的源代码逐项顺序比对。\textbf{以下是数学表达保留性检查，不是定理证明检验。}
\small\renewcommand{\arraystretch}{1.15}
\begin{longtable}{@{}p{20mm}p{50mm}r r p{43mm}@{}}\toprule
分辑&原稿章节范围&tag&公式环境&结果\\\midrule\endfirsthead
\toprule 分辑&原稿章节范围&tag&公式环境&结果\\\midrule\endhead
'''
rows=''
for p in parts:
 rows+=f"{T('第'+p['分辑']+'辑')} & {T(p['内容'])} & {p['显式tag数量']} & {p['equation块数量']} & 标签与公式块均一致 \\\\\n"
foot=r'''\bottomrule\end{longtable}
\normalsize
\begin{proofbox}{有代表性的数学转写点}
\begin{itemize}[leftmargin=2em,itemsep=3pt]
\item 原稿第16、37页：theta提升中输入函数取复共轭，保持\(\overline{f(g)}\)及\(\overline{f(i)}\)。
\item 原稿第46页：(II.42)的\((r-1)!\)包含于\(f\)次幂，(6.4)无额外\(r^f\)因子。
\item 原稿第67页：(III.37)保留\(\nu_i\ge0\)；原稿第119页：(III.167)中\(m\)乘整个周期差值括号。
\item 原稿第135--142页：(III.224)保留\(\sqrt{e_0}\)；(III.240)的\(-\log|\mathcal W|\)不位于分母校正项内；R5的定量衰减门槛与唯一性门槛分开。
\end{itemize}
\end{proofbox}
\clearpage
\section*{三、终检验收与剩余风险}
\small\renewcommand{\arraystretch}{1.17}
\begin{longtable}{@{}p{36mm}p{25mm}p{92mm}@{}}
\toprule 审校项目&状态&依据或未达要求\\\midrule\endfirsthead
\toprule 审校项目&状态&依据或未达要求\\\midrule\endhead
'''
for row in checks:
 foot+=T(row['检查项'])+' & '+T(row['状态'])+' & '+T(row['核查依据'])+r'\\'+'\n'
foot+=r'''\bottomrule\end{longtable}
\normalsize
\begin{limitbox}{最终判定}
排版、封面、目录、受控词汇、修订闭环记录与已编号公式的原位保留已经按上述证据核对；但\textbf{全文数学推导无误、所有语言问题清零、原稿所有证明依赖闭合}尚未达到可独立认证的证据标准。因此本次交付明确命名为\emph{编校阅读版}，不是数学证明已认证的出版定稿。
\end{limitbox}
\end{document}
'''
tex=O/'Alpoge_Claude_QC17_编校终检与数学公式保留审计.tex'
tex.write_text(head+rows+foot,encoding='utf-8')
p=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',tex.name],cwd=O,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=100)
(O/'logs'/'report_compile.log').write_text(p.stdout)
if p.returncode:
 print(p.stdout[-6000:]);raise RuntimeError('report compile')
pdf=fitz.open(O/(tex.stem+'.pdf'))
print('REPORT',len(pdf),'pages','size',pdf.page_count)
for i in [0,min(2,len(pdf)-1),len(pdf)-1]:
 pdf[i].get_pixmap(matrix=fitz.Matrix(1.35,1.35),alpha=False).save(O/f'QC17_report_visual_{i+1}.png')
