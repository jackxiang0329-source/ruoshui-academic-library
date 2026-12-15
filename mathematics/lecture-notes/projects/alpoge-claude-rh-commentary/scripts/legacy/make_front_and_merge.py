from pathlib import Path
import fitz,re,subprocess,json
O=Path('/mnt/data/riemann/Editorial_QC17_Publication_Layout');C=O/'components'
M=json.loads((O/'components_manifest.json').read_text())
for m in M:
 m['pdf']=str(C/('Part_'+m['no']+'_Editorial.pdf'))
 d=fitz.open(m['pdf']);m['pages']=len(d)
 tt=[]
 for i,page in enumerate(d):
  text=page.get_text(sort=True)
  m0=re.search(r'第[一二三四五六七八九十百]+章[ \n\r]+([^\n]{2,})',text)
  if m0:
   title=m0.group(1).strip()
   if title in ('原文',) or title.startswith('原稿'):pass
   tt.append([i,title])
 m['chapters']=tt
 print(m['no'],m['pages'],len(tt),m['title'])
# consistent glossary, explicitly avoiding invalid silent proof endorsement
G=[('one-sided criterion','单侧判据'),('smoothed prime-power sum','平滑化素数幂和'),('Mellin transform','梅林变换'),('Dirichlet character','狄利克雷特征'),('inert prime','惰性素数'),('split prime','分裂素数'),('complex multiplication','复乘'),('formal group','形式群'),('theta series','theta 级数'),('theta kernel','theta 核'),('theta lift','theta 提升'),('root discriminant','根判别式'),('mean slope','平均斜率'),('maximal slope','最大斜率'),('covolume','余体积'),('Gram matrix','Gram 矩阵'),('trace formula','迹公式'),('Bessel pairing','Bessel 配对'),('complex conjugation','复共轭'),('antilinear','共轭线性'),('valuation','赋值'),('local integrality','局部整性'),('cohomology','上同调'),('Lean formalization','Lean 形式化证明'),('conditional proof','条件性推导')]

def esc(s):
 # from rendered pdf, already human text; avoid special TeX characters
 s=s.replace('∕','/').replace('−','-')
 for a,b in [('\\',r'\textbackslash{}'),('&',r'\&'),('%',r'\%'),('#',r'\#'),('_',r'\_'),('$',r'\$'),('{',r'\{'),('}',r'\}')]:
  # braces in converted slash macro may be altered, avoid advanced sources
  if a in ['{','}']:continue
  s=s.replace(a,b)
 return s

base=r'''% !TEX program = xelatex
\documentclass[UTF8,11pt,oneside]{ctexbook}
\usepackage[a4paper,left=24mm,right=24mm,top=23mm,bottom=23mm,headheight=15pt]{geometry}
\usepackage{amsmath,amssymb,booktabs,longtable,tabularx,array,colortbl,tikz,xcolor,hyperref,fancyhdr,enumitem,microtype}
\usetikzlibrary{calc}
\setCJKmainfont{Noto Serif CJK SC}
\setCJKsansfont{Noto Sans CJK SC}
\setmainfont{DejaVu Serif}
\setsansfont{DejaVu Sans}
\definecolor{navy}{HTML}{19364B}
\definecolor{teal}{HTML}{0F6473}
\definecolor{sand}{HTML}{E9D9B7}
\definecolor{cream}{HTML}{F6F4EE}
\definecolor{soft}{HTML}{E8EFF1}
\definecolor{warm}{HTML}{835019}
\definecolor{charcoal}{HTML}{1C2932}
\hypersetup{colorlinks=true,linkcolor=navy,urlcolor=teal,pdftitle={黎曼 zeta 函数与 Alpoge-Claude 证明解读｜中文数学译注},pdfauthor={中文数学译注与审校}}
\setlength{\parindent}{2em}\setlength{\parskip}{4pt}
\emergencystretch=3em
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small\color{navy}Alpöge--Claude｜黎曼 $\zeta$ 函数}\fancyhead[R]{\small\color{teal}中文数学译注·排版修订版}\renewcommand{\headrulewidth}{.35pt}\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}}
\begin{document}
\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
 \fill[navy] (current page.south west) rectangle (current page.north east);
 \fill[cream] (current page.south west) rectangle ([yshift=67mm]current page.south east |- current page.south west);
 \fill[cream] ([yshift=0mm]current page.south west) rectangle ([yshift=68mm]current page.south east);
 \draw[sand,opacity=.26,line width=.8pt] ([xshift=148mm,yshift=-130mm]current page.north west) circle[radius=66mm];
 \draw[sand,opacity=.17,line width=.6pt] ([xshift=148mm,yshift=-130mm]current page.north west) circle[radius=84mm];
 \draw[sand,opacity=.12,line width=.45pt] ([xshift=148mm,yshift=-130mm]current page.north west) circle[radius=108mm];
 \foreach \n in {0,...,10}{
  \draw[white,opacity=.045,line width=.4pt] ([xshift=15mm,yshift={-25mm-16mm*\n}]current page.north west) -- ([xshift=-15mm,yshift={-25mm-16mm*\n}]current page.north east);
 }
 \draw[teal!65!white,line width=3pt] ([xshift=0mm,yshift=68mm]current page.south west) -- ([xshift=0mm,yshift=68mm]current page.south east);
 \node[anchor=north west,text=white,inner sep=0pt] at ([xshift=24mm,yshift=-27mm]current page.north west) {\sffamily\fontsize{10}{14}\selectfont MATHEMATICAL READING EDITION\quad /\quad 中文数学译注};
 \node[anchor=west,text=white,inner sep=0pt,text width=164mm,align=left] at ([xshift=24mm,yshift=-95mm]current page.north west) {\sffamily\bfseries\fontsize{29}{44}\selectfont 黎曼 $\zeta$ 函数\\与 Alpöge--Claude\\证明解读};
 \node[anchor=west,text=sand,inner sep=0pt,text width=162mm,align=left] at ([xshift=24mm,yshift=-149mm]current page.north west) {\fontsize{15}{25}\selectfont 中文译注・数学核验・结构整理};
 \node[anchor=west,text=white,opacity=.17,inner sep=0pt] at ([xshift=101mm,yshift=-195mm]current page.north west) {\fontsize{78}{95}\selectfont $\zeta(s)$};
 \node[anchor=north west,text=navy,inner sep=0pt,text width=160mm] at ([xshift=24mm,yshift=53mm]current page.south west) {\sffamily\bfseries\fontsize{14}{22}\selectfont 编校阅读版\quad 2026};
 \node[anchor=north west,text=charcoal,inner sep=0pt,text width=164mm,align=left] at ([xshift=24mm,yshift=41mm]current page.south west) {\fontsize{10.5}{17}\selectfont 以164页英文原稿为底本，整理证明结构、术语与公式。\\正文与历史质检记录分别编排；引用性证明输入按其实际证据状态表述。};
 \node[anchor=south east,text=teal,inner sep=0pt] at ([xshift=-24mm,yshift=15mm]current page.south east) {\sffamily\fontsize{9.5}{13}\selectfont 精装风格排印 · XeLaTeX / TikZ};
\end{tikzpicture}
\null\clearpage
\thispagestyle{empty}
\begin{center}
\vspace*{23mm}
{\sffamily\bfseries\color{navy}\fontsize{24}{34}\selectfont 黎曼 $\zeta$ 函数与\\Alpöge--Claude 证明解读}\par\vspace{9mm}
{\color{teal}\fontsize{15}{23}\selectfont 中文数学译注 · 编校阅读版}\par
\end{center}
\vspace{18mm}
\noindent\color{teal}\rule{\linewidth}{.9pt}\color{black}
\vspace{6mm}
\noindent\textbf{文献依据}\quad\textit{The Alpöge--Claude proof of the Riemann hypothesis explained for the Riemann zeta function}，2026年11月21日，英文164页。
\par\medskip
\noindent\textbf{整理方式}\quad{}对原稿重要论证进行中文译注、结构归纳与数学审校。保留原公式编号；与英文原稿不存在逐句覆盖关系，不应作为无删节译本使用。
\par\medskip
\noindent\textbf{证明状态}\quad{}“原稿内推导”表示底本提供所述推导；“条件性推导”表示必须引入明确假设；“引用输入”表示结果依赖文献或形式化证明。任何一个状态均不表示本书独立完成了整个黎曼猜想的证明认证。
\par\medskip
\noindent\textbf{编排说明}\quad{}十辑数学正文经过术语与提示框统一修订。历次QC1--QC16质检材料作为独立审校档案保存，以免过程性记录打断正文阅读。
\vfill
{\small\color{navy}Alpöge--Claude 证明解读 · 数学译注与审校\hfill 2026 / 编校阅读版}
\clearpage
\chapter*{总目录}
\noindent\color{teal}\rule{\linewidth}{.7pt}\color{black}
\small\setlength{\tabcolsep}{5pt}\renewcommand{\arraystretch}{1.17}
\begin{longtable}{@{}p{12mm}p{135mm}r@{}}
\toprule 编号 & 章节 & 页码 \\ \midrule\endfirsthead
\toprule 编号 & 章节 & 页码 \\ \midrule\endhead
'''
end=r'''\bottomrule
\end{longtable}
\clearpage
\chapter*{统一术语表}
\noindent\color{teal}\rule{\linewidth}{.7pt}\color{black}
\normalsize\renewcommand{\arraystretch}{1.18}
\begin{longtable}{@{}p{.48\linewidth}p{.46\linewidth}@{}}
\toprule 英文原词或通行称谓 & 本书中文用语 \\ \midrule\endfirsthead
\toprule 英文原词或通行称谓 & 本书中文用语 \\ \midrule\endhead
'''
last=r'''\bottomrule
\end{longtable}
\vspace{4mm}
\noindent\textbf{符号约定与证据标签。} 符号 $(M)$、$(B)$、$(C)$，以及编号 $(\mathrm{II}.n)$、$(\mathrm{III}.n)$ 依原稿。文中三种证据标签统一为“原稿内推导”“条件性推导”“引用输入”。所有局部模型、有限数值验算仅说明对应的有限命题。
\par\medskip
\noindent\textbf{引文提示。} “引用输入”所指 Lean 声明须进一步审查其完整假设与最终实例化；译注中出现完整推导链的图示时，亦应结合这一定义阅读。
\clearpage
\end{document}
'''

def generate(start_page):
 s=base
 curr=start_page
 for m in M:
  s+='\\rowcolor{soft}\\multicolumn{3}{@{}l}{\\color{navy}\\bfseries '+esc(m['title'])+r'\hfill 原稿 '+str(m['orig_first'])+'--'+str(m['orig_last'])+r' 页}\\'+'\n'
  for k,(rel,ch) in enumerate(m['chapters'],1):
   s+=f'{k} & '+esc(ch).replace('－','--')+f' & {curr+rel+1}'+r'\\'+'\n'
  curr+=m['pages']
 s+=end
 for eng,cn in G:
  s+=esc(eng)+' & '+esc(cn)+r'\\'+'\n'
 s+=last
 return s
# Fixed point on front matter page count; body start is 0-based offset N -> physical page N+1.
N=6
for iteration in range(4):
 t=generate(N)
 (O/'Frontmatter_Designed.tex').write_text(t,encoding='utf-8')
 proc=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','Frontmatter_Designed.tex'],cwd=O,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=100)
 (O/'logs'/f'front_{iteration}.log').write_text(proc.stdout)
 if proc.returncode:
  print(proc.stdout[-6000:]);raise RuntimeError('front compile')
 N2=len(fitz.open(O/'Frontmatter_Designed.pdf'))
 print('front pass',iteration, N, '->',N2)
 if N2==N:break
 N=N2
else: raise RuntimeError('front page count not stable')
# preserve the first page/cover; merge all 10 chapters and append precise destination bookmarks.
out=fitz.open();front=fitz.open(O/'Frontmatter_Designed.pdf');out.insert_pdf(front)
marks=[[1,'封面',1],[1,'编校说明',2],[1,'总目录',3],[1,'统一术语表',N]]
starts=[]
for m in M:
 start=len(out)
 d=fitz.open(m['pdf']);out.insert_pdf(d)
 starts.append({'part':m['no'],'title':m['title'],'pdf_start':start+1,'num_pages':m['pages'],'original':f"{m['orig_first']}--{m['orig_last']}"})
 marks.append([1,m['title'],start+1])
 for j,(rel,title) in enumerate(m['chapters'],1):
  marks.append([2,f'{j}. {title}',start+rel+1])
# Physical page numbers: cover omitted, unobtrusive right-aligned page footer.
for i in range(1,len(out)):
 page=out[i];W=page.rect.width;H=page.rect.height
 area=fitz.Rect(W-53,H-43,W-23,H-23)
 page.insert_textbox(area,str(i+1),fontname='helv',fontsize=9.5,color=(.10,.21,.29),align=2,overlay=True)
out.set_toc(marks)
path=O/f'Alpoge_Claude_中文译注_QC17_统一排版阅读版_{len(out)}页.pdf'
out.save(path,garbage=4,deflate=True)
(O/'book_structure.json').write_text(json.dumps({'pages':len(out),'front_pages':N,'parts':starts,'bookmarks':len(marks)},ensure_ascii=False,indent=2))
print('OUTPUT',path,'pages',len(out),'TOC',len(marks));print(starts)
for i in [0,1,2,max(0,N-1),N,N+1,len(out)-1]:
 pix=out[i].get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False)
 pix.save(O/f'QC17_visual_{i+1:03d}.png')
