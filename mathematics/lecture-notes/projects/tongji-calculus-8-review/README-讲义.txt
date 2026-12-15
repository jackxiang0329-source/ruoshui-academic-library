同济高等数学（第八版）系统复习讲义 V7.0
整理：三千弱水杂谈

主文件：gaoshu_notes.tex；topics/ 为专题与公式速查，advanced/ 为进阶与跨章综合，deep/ 为 V6 深化专题，sections/ 为 V7 逐节拓展。ElegantBook 4.7 原始类和字体兼容类均保留。封面图本地化，水印、框架图与新增图均为 LaTeX/TikZ。

编译：安装完整 TeX Live（含 XeLaTeX、Biber、xdvipdfmx）及 Poppler（pdfinfo、pdftotext），在项目目录执行 bash build.sh。脚本使用临时目录，逐次复编译、检查目录与书签一致性，确认 PDF 可解析后更新 PDF 和 BUILD.log。若编译失败，保留上一版成品。
数学计算验证：安装 SymPy，执行 python verify_math.py；本轮实际日志为 MATH-CHECK.log。该脚本检验代表性计算，不证明全部定理与定义正确。

本轮在29个教材编号小节中加入40个例题模块、15个理论框、9个易错辨析框及5张 TikZ 图，修订全微分误差界表述。累计349例题模块、132道自测与训练题；实编156页，目标300页未达到。原12章82节、12章知识框架图和品牌水印保留。
基线：ca4d38a69735e9d6d0216eb5714c420886acd89e
PDF SHA-256：46f7d2149875d5be4fd5db688310e3708f6977211f80fc467e6e148e9e923521
