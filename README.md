# 若水 · 解析几何

大学解析几何综合讲义、教材整理及习题解析。统一采用 LaTeX 源码与 ElegantBook 中文模板；各书独立编译。下表为 2026-11-27 整理时的仓库已有进度，不代表全部内容通过终审。

## 资料目录

| 资料 | TeX 文件数 | 最新已记录进度 |
|---|---:|---|
| [大学解析几何综合讲义](books/analytic-geometry-notes/main.tex) | 2 | 1,094 道独立解析例题；部分参考书原件缺页 |
| [高红铸等《空间解析几何（第三版）》](books/gao-hongzhu-space-analytic-geometry-3e/main.tex) | 1 | 216/216 页登记；300 道编号题 |
| [高红铸等《空间解析几何习题精解（第三版）》](books/gao-hongzhu-space-analytic-geometry-solutions-3e/main.tex) | 1 | 237/237 页登记；300 道编号题 |
| [丘维声《解析几何》课后答案](books/qiu-weisheng-analytic-geometry-answers/main.tex) | 1 | 130/130 页登记；258 道编号题 |
| [任明明、张世金《解析几何全程导学及习题全解（第四版）》](books/ren-mingming-zhang-shijin-analytic-geometry-guide-4e/main.tex) | 1 | MD 正文 20,821 行覆盖；256 道习题、33 道例题 |
| [徐阳、杨兴云《空间解析几何及其应用》](books/xu-yang-yang-xingyun-space-analytic-geometry-applications/main.tex) | 2 | MD 范围覆盖；原图及终审待完成 |
| [李养成《空间解析几何（新版）》](books/li-yangcheng-space-analytic-geometry-2007/main.tex) | 1 | 2007 年版；MD 范围覆盖，92 处图待嵌入 |
| [邵森、李秉、萧永震《空间解析几何解题指导》](books/shao-sen-li-bing-xiao-yongzhen-space-analytic-geometry-guide/main.tex) | 6 | 八章及附录已整理；原图及终审待完成 |
| [杨文茂、李全英《空间解析几何习题集》](books/yang-wenmao-space-analytic-geometry-exercises/main.tex) | 1 | 34 节、704 个顶层题号；MD 区段剩余 0 行 |

## 编译

安装 XeLaTeX、latexmk、[ElegantBook](https://github.com/ElegantLaTeX/ElegantBook) 及所需中文字体和宏包。进入相应书籍目录再执行：

```sh
cd books/analytic-geometry-notes
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

其他书籍同理；PDF 与临时编译产物不提交。正式 ElegantBook 整书编译、原图恢复与逐题数学复核尚待完成，不把阅读登记或正文区段覆盖等同于最终定稿。

## 管理规范

- 所有书籍放在 `books/`，一书一目录，目录使用小写英文与连字符，版次采用 `3e`、`4e` 或出版年份；入口统一为 `main.tex`，正文可拆为 `chapters.tex`、`chapterNN.tex`、`chapterNN-NN.tex`、`appendix.tex`，每书 TeX 源文件不超过 6 个。
- 新批次先读取 main 最新提交及实际路径，不重建历史旧目录；更新对应源码与本页最新进度，详细记录追加到 [进度与质检台账](docs/progress.md)。
- 公式使用 LaTeX，保留题号、来源、存疑项及严格数学条件；不以重复文字或重复文件充数。
- 高红铸两书与丘维声答案的 583 页均已登记，仍有至少 14 个已标记编号条目待补图或小问（非全部剩余问题总数）。完整历史及其他任务进度见台账。

## 历史记录

[进度与质检台账](docs/progress.md) 保留改名前的全部进度、来源和质检记录；历史段落中的旧路径与命令仅用于追溯，当前入口以本页为准。

## 严格质检状态

2026-11-27：全仓16个TeX源文件已完成第一轮静态检查；综合讲义末22题及高红铸两书指定题组已作专项数学复核，19组独立精确断言通过。已修正适用条件与区域边界表述，保留原件差异及缺图待核项。全仓逐题终审、正式 ElegantBook 编译及视觉验收尚未完成，详情见[质检台账](docs/progress.md)。

2026-11-27 第二轮：综合讲义全局第1—191条（第一章181题及第二章10题）逐题复核，63组独立精确代数断言通过，17题原位校订；未新增试题或源文件。与第一轮末22题不重叠，累计213条有专项复核记录，余881条待本轮系列逐题复核；不是全仓终审完成率。详见台账。

2026-11-27 第三轮：复核综合讲义第192—320条129题，43组精确符号断言通过，原位修订26题；累计342/1094题已有专项复核记录，剩余752题尚未纳入本系列复核。全仓最终数学验收及正式编译仍待完成。

2026-11-27 第四轮：逐题复核综合讲义第321—480条160题，70组精确断言全部通过，原位修订33题；累计502/1094条有专项复核记录，余592条待本系列复核。第三章178题已覆盖，第四章从第481条接续；全仓终审及正式编译未完成。

2026-11-27 第五轮：复核综合讲义第481—640条160题，62条精确断言（涉及55题）通过，原位修订41题；累计662/1094题有专项复核记录，余432题待本系列复核。正式编译与全仓最终验收尚未完成。

2026-11-27 第六轮：复核综合讲义第641—780条140题，62条精确断言（涉及52题）通过，原位修订41题；累计802/1094题有专项复核记录，余292题待本系列复核。正式编译与全仓终审尚未完成。
