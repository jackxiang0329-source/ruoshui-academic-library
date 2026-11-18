# 《数学分析题解精粹》第三版习题解析

[最新逐题质检](QA-CH02-SECOND-160-173.md)。第 160–173 题二校完成，累计二校 173 题。续审从第 174 题开始。

[前批逐题质检](QA-CH02-SECOND-145-159.md)。第 145–159 题二校完成，累计二校 159 题。续审从第 160 题开始。

[前批逐题质检](QA-CH02-SECOND-134-144.md)。第 134–144 题二校完成，累计二校 144 题。续审从第 145 题开始。

[前批逐题质检](QA-CH02-SECOND-123-133.md)。第 123–133 题二校完成，累计二校 133 题。续审从第 134 题开始。

[前批逐题质检](QA-CH02-SECOND-111-122.md)。第 111–122 题二校完成，累计二校 122 题。续审从第 123 题开始。

[前批逐题质检](QA-CH02-SECOND-91-110.md)。第 91–110 题二校完成，累计二校 110 题。续审从第 111 题开始。

[前批逐题质检](QA-CH02-SECOND-61-90.md)。第 61–90 题二校完成，累计二校 90 题。续审从第 91 题开始。

[前批逐题质检](QA-CH01-CH02-SECOND-31-60.md)。第 31–60 题二校完成，累计二校 60 题。续审从第 61 题开始。

[前批逐题质检](QA-CH01-SECOND-01-30.md)。第一章第 1–30 题二校完成，续审从第 31 题开始。

[前批逐题质检](QA-APPENDIX.md)。附录模拟试题两套共 25 题已核完。正文 1055 道编号题及附录 25 题已有本轮逐题复核记录。

[前批逐题质检](QA-CH10-1007-1055.md)。第 1007–1055 题共 49 题，第十章编号题已核完，下一题是附录模拟一第 1 题。

[前批逐题质检](QA-CH10-987-1006.md)。第十章第 987–1006 题共 20 题，续审从 1007 开始。

[前批逐题质检](QA-CH09-CH10-967-986.md)。第 967–986 题共 20 题，第九章编号题全部复核，第十章续审从 987 开始。

[前批逐题质检](QA-CH09-934-966.md)：934–966 共 33 题对照扫描，下一题 967。

[前批逐题质检](QA-CH09-914-933.md)：本批核对914–933共20题，下一题934。PDF未重编。

[前批逐题质检](QA-CH09-894-913.md)：本批核对894–913共20题，下一题914。PDF未重编。

[前批逐题质检](QA-CH08-881-893.md)：本批核对881–893共13题，第八章来源核对齐备，下一题894。PDF未重编。

[前批逐题质检](QA-CH08-861-880.md)：核对861–880共20题，下一题881。PDF未重编。

[前批逐题质检](QA-CH08-836-860.md)：本批核对836–860共25题，下一题861。PDF未重编。

[前批逐题质检](QA-CH08-816-835.md)：本批完成816–835共20题，下一题836。PDF未重编。

[前批逐题质检](QA-CH08-799-815.md)：本批完成第 799–815 题来源与数学核查，下一题 816。本次未重编 PDF。

[前批逐题质检](QA-CH08-777-798.md)：本批完成第 777–798 题原页与证明核对，下一题为 799。本次修改尚未重编 PDF。

[当前推进与断点](../../docs/CONTINUE.md) · [2026-11-18 证明校读](REVIEW-2026-11-18.md)

采用仓库中的官方 ElegantBook 4.7、A4、XeLaTeX，与《数学分析习题课讲义》共用 `books/lecture-notes/layout.tex`。唯一主文件为 `main.tex`，分章源码为 `ch01.tex` 至 `ch10.tex` 及 `appendix.tex`。

正文 1055 道编号题，附录两套模拟试题 25 道，共 1080 道。正文编号题与两套附录试题均已完成本轮复核，完整进度见 [PROGRESS.md](PROGRESS.md)，构建和审校状态见 [quality-check.md](quality-check.md)。

## 构建

依照仓库 `docs/build.md` 安装完整的TeX Live中文与XeLaTeX依赖、newtx字体、Liberation Sans、biblatex、bbding和adforn。在仓库根目录运行：

```sh
make problem-solving-essence
```

输出为 `build/problem-solving-essence/main.pdf`。本目录的 `solutions.pdf` 为实际编译后更新的受控阅读版本。若只安装了不完整的TeX树，还需正确建立文件名数据库及XeLaTeX格式；不能以静态检查冒充编译成功。

## 核验

    python3 books/problem-solving-essence/check_source.py
    python3 books/problem-solving-essence/verify_ch04_math.py
    python3 books/problem-solving-essence/verify_ch04_ch05_math.py
    python3 books/problem-solving-essence/verify_ch06_ch07_math.py

后三条需要 SymPy，用于复算第 300–776 题中的选定恒等式、积分、渐近系数和端点值。完整的逐题定位见 [录入进度](PROGRESS.md)。

