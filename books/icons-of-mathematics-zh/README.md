# 《数学图标：二十个关键图像的探索》中文译稿

原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（Mathematical Association of America，2011）。唯一译本底本为用户提供的347页英文原版PDF。仓库为私人审校用途；未确认获原著及配图公开传播、出版或商业使用授权。

## 已完成的首轮源稿录入

- **20章正文及158道章末挑战题**：原著印刷1—260页；文件在`chapters/`下。
- **158道书末解答**：原著印刷261—308页；文件为`solutions/sol01.tex`—`sol20.tex`。原著解答另有孤立编号1.8，而原书第1章原题止于1.7，该段单列、不计入158道。
- **参考文献160条**：原著印刷309—319页。按照原书字母顺序保留学术著作及论文正式题名、作者、期刊、卷期、年份、出版商及原始网址，源稿见`backmatter/refs-01-a-e.tex`、`refs-02-f-n.tex`、`refs-03-o-y.tex`，汇总于`backmatter/references.tex`。
- **中英对照主题索引354个词目与子词目行**：原著印刷321—326页的双栏提取原先误并两对词目，已纠正为354条。原版英文字段与页码源稿保留在`backmatter/source-index-a-m.tex`、`source-index-m-z.tex`；对应中文首轮译名存于`backmatter/index-zh-a-m.tex`、`index-zh-m-z.tex`，由`source-index.tex`作为中英对照索引呈现。**现有索引页码均为英文版原书印刷页码，不是中文版实际页码；中文排序与按中文版重分页的正式索引仍待完成。**
- **作者简介**：原著印刷327页（PDF物理346页），两位作者的中文简介已录入`backmatter/about-authors.tex`。
- **481组原版图像建立了引用和PDF裁切映射**：正文387组、解答附图94组；图号清单及严格预检分别见`tools/extract_figures.py`和`tools/verify_figures.py`。图像建档不表示PNG已生成或图上原文标注已中文化。

主文件`main.tex`依照正文、挑战题、解答、参考文献、原书索引、作者简介的顺序引用。进度见`progress.md`；原书数学及编辑勘误、审校边界见`quality-check.md`；专业术语见`terminology.md`。

## 仍未通过的终版门槛

**首轮录入完成不代表出版级终稿完成。** 仍需对数学证明和定义域、图文对应关系、全文中文术语进行独立终校，完成中文词目二次核校并将索引改为准确的中文版页码，核查所有英文图像上的文字，并完成封面、目录和页眉页脚的正式版式验收。

GitHub项目现仍缺全部481张PNG二进制图源，严格图像预检将阻止缺图PDF发布；用户指定的**官方 ElegantBook 4.7**尚未替换现有自制风格兼容类。三轮XeLaTeX、逐页PDF验收及干净目录独立复编没有成功证据。

按用户本次要求，本轮所有源码、索引、书目和文档变动均直接推送到私有GitHub，**不在本地生成PNG、PDF、ZIP或其他交付文件**。
