#!/usr/bin/env python3
"""Verify explicit preferred terminology across the published LaTeX sources."""
from pathlib import Path
import re
import sys
from qa_backmatter_archive import original_text, verify

verify()

root=Path(__file__).resolve().parent
names=(["main.tex","chapters/intro.tex"]
       + [f"chapters/ch{i:02}.tex" for i in range(1,21)]
       + ["chapters/partII.tex","chapters/partIII.tex",
          "chapters/index_original.tex","chapters/authors.tex"])
prohibited={
    "正三角形":"等边三角形",
    "算术平均值":"算术平均数",
    "几何平均值":"几何平均数",
    "调和平均值":"调和平均数",
    "三连方块":"三连方",
    "四连方块":"四连方",
    "六连方块":"六连方",
    "麦比乌斯带":"莫比乌斯带",
    "希伦公式":"海伦公式",
    "带饰":"饰带",
}
draft_regexes=(
    r"待翻译|待补充|待识别的|草稿占位|插图占位",
    r"独立(?:数学|代数|几何|向量|解析)核验",
    r"随本轮提交|数学回归脚本|译校说明",
)
errors=[]
all_text=[]
for name in names:
    content=(original_text(name) if name in ("chapters/index_original.tex","chapters/authors.tex")
             else (root/name).read_text(encoding="utf-8"))
    all_text.append(content)
    for bad,preferred in prohibited.items():
        if bad in content:
            errors.append(f"{name}: {bad} -> {preferred}")
    for pat in draft_regexes:
        for m in re.finditer(pat,content):
            line=content.count("\n",0,m.start())+1
            errors.append(f"{name}:{line}: draft/editorial wording {m.group(0)}")
text="\n".join(all_text)
for required in ("等边三角形","算术平均数","几何平均数","海伦公式",
                 "莫比乌斯带","三连方","四连方","六连方","饰带","费马点",
                 "双旋正三角柱","外位似中心","菱形十二面体"):
    if required not in text:
        errors.append(f"Required preferred term missing: {required}")
if errors:
    print("Terminology audit FAILED:",file=sys.stderr)
    for e in errors:print(" -",e,file=sys.stderr)
    sys.exit(1)
print(f"Terminology audit OK: {len(names)} content files, "
      f"{len(prohibited)} prohibited variants, "
      f"{len(draft_regexes)} editorial-pattern checks.")
