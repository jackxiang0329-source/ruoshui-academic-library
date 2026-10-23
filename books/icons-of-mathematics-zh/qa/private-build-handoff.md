# 《数学图标》六批裁切质检后的正式构建交接

更新：2026-10-23。源码位置：私有仓库 \`jackxiang0329-source/math_tran\` 的 \`books/icons-of-mathematics-zh/\`。

## 已经真实提交的机制

- **官方ElegantBook 4.7**：\`elegantbook.cls\`已换成用户2026-10-22上传 \`elegantbook.zip\` 中的官方类，Git blob **\`ad8bb9ce1d0669c8846cc90708901b823aedb72e\`**，与官方ElegantLaTeX/ElegantBook当前默认分支相同；保留LPPL许可文件\`ELEGANTBOOK-LICENSE.txt\`。主文件使用 \`lang=cn,chinesefont=nofont,scheme=chinese\`，在XeLaTeX中指定Noto CJK。
- **严格缺图失败**：主文件两个插图命令（正文、解答）均在缺PNG时触发\`\\PackageError\`，禁止原先“全部跳过插图但生成PDF”的假成功行为。\`tools/verify_figures.py\`仍对缺481张PNG直接失败，不予绕过。
- **本书原PDF唯一校验值**：2026-10-23直接计算用户347页源PDF：SHA-256 \`ad4b1c374a8e47676c1e4c73338dea076d72761c21b4003c5bb4f544119a2473\`。其他版本、其他分页的原书不得无校验地覆盖。
- **图像私有流水线**：\`tools/prepare_private_figures.py\`读取合法持有的347页PDF和本书已核验的481组坐标，临时生成481幅PNG及\`source_manifest.json\`；不覆盖已有图源。\`tools/verify_figures.py\`检查源码引用及PNG，\`tools/verify_private_manifest.py\`复验481张图片的原PDF SHA-256、图号、坐标、尺寸和逐张哈希。
- **GitHub手动构建**：\`.github/workflows/build-icons-private.yml\`仅在私有仓库的Actions手动运行时执行，下载校验过的原书→提取481图→校验清单→安装官方类所需字体→XeLaTeX三轮→验证A4与实际嵌入图像数→只上传7天的**未终验PDF Artifact**，不自动发布Release或把原PDF写入Git树。普通\`build-pdf.yml\`缺481PNG仍会失败，这是刻意的质量阻断。

## 在GitHub完成一次私有试编的方法

1. 保持仓库Private。打开仓库的 **Releases → Draft a new release**，创建标签 \`icons-original-private\`，上传手中合法持有的同版原书PDF，**附件文件名必须为\`icons-original.pdf\`**；先作为私有仓库内部审校资产，绝不可转成公开仓库。也可改用GitHub仓库Secret \`ICONS_SOURCE_PDF_URL\`，值为具访问授权、可在运行时下载的临时HTTPS签名地址，避免在workflow输入栏明文填链接。二者选一种即可。
2. 打开 **Actions → Build Icons of Mathematics from private original → Run workflow**。流水线首先对原书执行固定SHA-256检查，避免错误版本的PDF导致481组图片全部错位。无需也不应把原书放进Git提交历史。
3. 若构建成功，从该运行记录下载 \`icons-of-mathematics-zh-unreviewed-pdf\` Artifact（临时保留7天），其中有PDF、原图来源摘要和三轮编译日志。**它仅是待质检样本，不是正式Release**。再执行逐页数学图证、中文标注与版权、封面目录、浮动图题与页面索引的出版验收。
4. 若Actions继续出现\`failed\`而作业\`steps=[]\`，说明GitHub并未真正启动shell步骤；此时**不能归因于TeX源码**，须从仓库Actions执行权限/账单/配额/保护规则排查。只有日志明确运行过XeLaTeX、图片校验和PDF检查，才能认定工作流通过。

## 本地仅供独立复现的命令（不产生聊天交付文件）

使用用户私有原书的**实际**磁盘路径：

\`\`\`bash
cd books/icons-of-mathematics-zh
python3 -m pip install pymupdf
python3 tools/audit_figure_clips.py --pdf "/absolute/path/icons-original.pdf"
python3 tools/prepare_private_figures.py "/absolute/path/icons-original.pdf" \
    --expect-sha256 ad4b1c374a8e47676c1e4c73338dea076d72761c21b4003c5bb4f544119a2473
python3 tools/verify_figures.py
python3 tools/verify_private_manifest.py
for pass in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex; done
\`\`\`

如果先抽样检查几个重要图号，使用\`--only 1.1,S14.4,S20.5 --output-dir /tmp/icons-sample\`，输出清单标明\`complete=false\`，**不允许将抽样图片当作完整成书结果**。

## 不得提前宣称完成的事项

- 六批481/481是**原书图像定位、原版裁切与图号**的计划性覆盖；并不是正式中文版PDF中481组已经存在或逐页出版视觉验收通过。
- 本轮**没有上传481组PNG到Git树**，没有把用户22MB原著PDF上传到仓库Release，**也没有成功运行正式成书工作流**。这需要符合上述步骤的私有PDF输入。
- 中文图中文字、照片历史材料公开传播授权、索引在中文版实际页码、XeLaTeX三遍与独立复编均须有真实证据。
