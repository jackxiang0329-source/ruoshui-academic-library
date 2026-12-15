#!/usr/bin/env python3
"""Convert the inventory's Markdown review notes to typeset TeX."""
import json
import re
from pathlib import Path

WORK = Path(__file__).resolve().parent / "_generated"
SPECIAL = str.maketrans({"\\": r"\textbackslash{}", "&": r"\&", "#": r"\#", "%": r"\%", "_": r"\_",
                         "^": r"\textasciicircum{}", "{": r"\{", "}": r"\}"})
SYMBOLS = {
    "−": "-", "≤": r"\le", "≥": r"\ge", "→": r"\to", "↔": r"\leftrightarrow",
    "↦": r"\mapsto", "↑": r"\uparrow", "∪": r"\cup", "∈": r"\in", "≈": r"\approx",
    "≠": r"\ne", "≡": r"\equiv", "∧": r"\land", "¬": r"\neg", "₊": "{}_{+}",
    "₁": "{}_1", "₂": "{}_2", "₃": "{}_3", "ₙ": "{}_n", "ᵀ": r"{}^{\mathsf T}",
    "⁻¹": "{}^{-1}", "¹": "{}^1", "²": "{}^2", "³": "{}^3", "⁵": "{}^5", "ⁿ": "{}^n",
    "√": r"\surd", "Σ": r"\Sigma", "∘": r"\circ", "λ": r"\lambda", "ρ": r"\rho",
    "θ": r"\theta", "α": r"\alpha", "ε": r"\varepsilon", "δ": r"\delta",
    "π": r"\pi", "η": r"\eta", "μ": r"\mu", "±": r"\pm", "×": r"\times",
}
SYMBOL = re.compile("|".join(map(re.escape, sorted(SYMBOLS, key=len, reverse=True))))

def review_text(text):
    # A few legacy Markdown notes escaped absolute-value commands twice.
    text = text.replace(r"\\vert", r"\vert")
    chunks = re.split(r"(\$[^$]+\$|\x60[^\x60]+\x60)", text)
    result = []
    for part in chunks:
        if part.startswith("$"):
            result.append(part)
        else:
            part = part.replace(r"\ ", " ")
            part = re.sub(r"\\vert\s*([0-9][^$\\]*?)\\vert\s*", r"|\1|", part)
            result.append(SYMBOL.sub(lambda m: r"\ensuremath{" + SYMBOLS[m.group()] + "}",
                                     part.strip(chr(96)).translate(SPECIAL)))
    return "".join(result)

def main():
    inventory = json.loads((WORK / "inventory.json").read_text(encoding="utf-8"))
    with (WORK / "review-rows.tex").open("w", encoding="utf-8") as output:
        for v in inventory["volumes"]:
            if v["number"] > 1:
                print(r"\clearpage", file=output)
            print(r"\subsection*{" + rf'{v["number"]:02d} \quad {v["title"]}' + "}", file=output)
            print(r"\begin{longtable}{@{}L{.09\linewidth}L{.87\linewidth}@{}}", file=output)
            print(r"\toprule 图号 & 数学核验依据\\ \midrule \endhead \bottomrule \endfoot", file=output)
            for f in v["figures"]:
                print(f'{f["number"]:03d} & ' + review_text(f["review"]) + r"\\", file=output)
            print(r"\end{longtable}", file=output)

if __name__ == "__main__":
    main()
