% Elegant-style self-contained book class, adapted for this learning material.
% Not the official ElegantLaTeX/ElegantBook class. See README.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{elegantbook}[2026/10/26 Local elegant-style Chinese mathematics book class]
\LoadClass[UTF8,11pt,oneside,openany,a4paper,fontset=none]{ctexbook}
\RequirePackage{fontspec}
\RequirePackage{xeCJK}
\setmainfont{Noto Serif}
\setsansfont{Lato}
\setmonofont{DejaVu Sans Mono}[Scale=.84]
\setCJKmainfont[BoldFont=Noto Sans CJK SC,ItalicFont=Noto Serif CJK SC,ItalicFeatures={FakeSlant=0.15}]{Noto Serif CJK SC}
\setCJKsansfont{Noto Sans CJK SC}
\setCJKmonofont{Noto Sans Mono CJK SC}
\RequirePackage{geometry}
\geometry{a4paper,top=27mm,bottom=25mm,left=25mm,right=25mm,headheight=24pt,headsep=7mm,footskip=11mm}
\RequirePackage{xcolor}
\definecolor{elegantnavy}{HTML}{17364A}
\definecolor{elegantteal}{HTML}{167B83}
\definecolor{elegantgold}{HTML}{C99A56}
\definecolor{elegantfog}{HTML}{F0F7F8}
\definecolor{elegantgray}{HTML}{667680}
\definecolor{elegantpaper}{HTML}{FCFDFC}
\RequirePackage{microtype}
\RequirePackage{amsmath,amssymb,amsthm,mathtools}
\RequirePackage{booktabs,tabularx,longtable,array}
\RequirePackage{tikz}
\usetikzlibrary{calc,arrows.meta,positioning,patterns,decorations.pathreplacing}
\RequirePackage[most]{tcolorbox}
\RequirePackage{fancyhdr}
\RequirePackage{enumitem}
\RequirePackage{titlesec}
\RequirePackage{hyperref}
\RequirePackage{cleveref}
\RequirePackage{graphicx}
\RequirePackage{multicol}
\hypersetup{unicode=true,colorlinks=true,linkcolor=elegantteal,citecolor=elegantteal,urlcolor=elegantteal,pdfauthor={数学分析专题},pdftitle={数学分析中的数列上下极限}}
\setlist[enumerate]{leftmargin=2.25em,itemsep=2pt,topsep=3pt}
\setlist[itemize]{leftmargin=2em,itemsep=2pt,topsep=3pt}
\setlength{\parindent}{2em}
\setlength{\parskip}{3.5pt}
\linespread{1.25}
\allowdisplaybreaks[2]
\ctexset{chapter={format={\centering\Huge\bfseries\color{elegantnavy}},name={第,章},number={\chinese{chapter}},beforeskip=12pt,afterskip=30pt},section={format={\Large\bfseries\color{elegantteal}},beforeskip=22pt,afterskip=9pt},subsection={format={\large\bfseries\color{elegantnavy}},beforeskip=15pt,afterskip=6pt}}
\titleformat{\paragraph}[runin]{\normalsize\bfseries\color{elegantteal}}{}{0pt}{}[\,]
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{elegantgray}数学分析中的数列上下极限}
\fancyhead[R]{\small\color{elegantgray}数学分析专题}
\fancyfoot[C]{\small\color{elegantgray}\thepage}
\renewcommand{\headrulewidth}{.5pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{elegantgold}\leaders\hrule height \headrulewidth\hfill}}
\newtheoremstyle{elegantthm}{8pt}{8pt}{\normalfont}{} {\bfseries\color{elegantnavy}}{.}{.6em}{}
\theoremstyle{elegantthm}
\newtheorem{property}{性质}
\newtheorem{lemma}{引理}
\newtheorem{theorem}{定理}
\newtheorem{example}{例}
\newtheorem{exercise}{习题}
\renewcommand{\proofname}{证明}
\newtcolorbox{keyidea}[1][]{enhanced,breakable,colback=elegantfog,colframe=elegantteal!65,boxrule=.6pt,arc=1mm,left=3mm,right=3mm,top=2mm,bottom=2mm,fonttitle=\bfseries,title={核心结论},#1}
\newtcolorbox{caution}[1][]{enhanced,breakable,colback=elegantgold!7,colframe=elegantgold!85!black,boxrule=.6pt,arc=1mm,left=3mm,right=3mm,top=2mm,bottom=2mm,fonttitle=\bfseries,title={注意},#1}
\newtcolorbox{proofnote}[1][]{enhanced,breakable,colback=white,colframe=elegantnavy!30,boxrule=.45pt,arc=1mm,left=3mm,right=3mm,top=2mm,bottom=2mm,#1}
