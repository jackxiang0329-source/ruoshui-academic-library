"""Check actual book PDF, auxiliary labels and printed index using Poppler.
This is a structural preflight, not a substitute for visual or mathematical review.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess


def poppler(*args):
    return subprocess.run([str(a) for a in args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, encoding="utf-8").stdout


def normalize(s):
    return re.sub(r"\s+", "", s).replace("--", "–")


def audit(pdf, aux, catalog, log):
    errors, warnings = [], []
    def require(ok, message):
        if not ok:
            errors.append(message)
    data = json.loads(catalog.read_text(encoding="utf-8"))
    expected = [f"{i:03d}" for i in range(1, 301)]
    require([x["id"] for x in data] == expected, "catalog IDs must be 001–300")
    require(len({x["slug"] for x in data}) == 300, "catalog figure slugs must be unique")
    info = poppler("pdfinfo", pdf)
    pages = int(re.search(r"(?m)^Pages:\s+(\d+)", info)[1])
    require(re.search(r"(?m)^Title:\s+平面几何之美\s*$", info) is not None, "PDF title mismatch")
    require(re.search(r"(?m)^Author:\s+三千弱水杂谈\s*$", info) is not None, "PDF author mismatch")
    sizes = re.findall(r"(?m)^Page\s+(\d+) size:\s+([\d.]+) x ([\d.]+) pts", poppler("pdfinfo", "-f", "1", "-l", str(pages), pdf))
    require(len(sizes) == pages and all(int(n) == i and abs(float(w)-595.28) < .2 and abs(float(h)-841.89) < .2 for i, (n, w, h) in enumerate(sizes, 1)), "expected A4 size on every page")
    text = poppler("pdftotext", "-layout", pdf, "-")
    page_text = text.split("\f")
    if page_text and not page_text[-1].strip():
        page_text.pop()
    require(len(page_text) == pages, "text extraction page count mismatch")
    require(all(p.strip() for p in page_text), "blank extracted page")
    require("\ufffd" not in text, "replacement character in extracted text")
    require("平面几何之美" in normalize(page_text[0]), "cover title missing")
    label_rows = re.findall(r"(?m)^\\newlabel\{((?:geo|fig):[^}]+)\}\{\{([^{}]*)\}\{(\d+)\}\{.*\}\{([^{}]+)\}\{[^{}]*\}\}$", aux.read_text(encoding="utf-8"))
    labels = {k: (n, int(p), d) for k, n, p, d in label_rows}
    expected_labels = {"geo:" + x["id"] for x in data} | {"fig:" + x["slug"] for x in data}
    require(len(label_rows) == len(labels) == 600 and set(labels) == expected_labels, "missing, extra or duplicate aux labels")
    dest_rows = re.findall(r'(?m)^\s*(\d+)\s+\[\s*XYZ\s+([-\d.]+)\s+([-\d.]+)\s+[^\]]+\]\s+"([^"\n]+)"\s*$', poppler("pdfinfo", "-dests", pdf))
    dests = {name: int(p) for p, _, _, name in dest_rows}
    heights = {name: float(y) for _, _, y, name in dest_rows}
    require(len(dests) == len(dest_rows), "duplicate PDF destinations")
    require(len({v[2] for v in labels.values()}) == len(labels), "duplicate theorem/figure destination names")
    require(all(1 <= p <= pages for p in dests.values()), "destination page out of bounds")
    for label, (_, page, dest) in labels.items():
        require(dest in dests and dests[dest] == dests.get(f"page.{page}"), f"destination mismatch: {label}")
    for chapter in range(1, 16):
        require(f"chapter.{chapter}" in dests, f"chapter destination missing: {chapter}")
    caption_pages = {}
    for i, p in enumerate(page_text, 1):
        for n in re.findall(r"图\s*(\d+\.\d+)\s*[:：]", p):
            caption_pages.setdefault(n, []).append(i)
    require(sum(map(len, caption_pages.values())) == len(caption_pages) == 300, "missing or duplicate printed figure captions")
    distant = []
    for x in data:
        h, f = labels.get("geo:" + x["id"]), labels.get("fig:" + x["slug"])
        if h is None or f is None:
            continue
        require(caption_pages.get(f[0]) == [dests.get(f[2])], f"printed caption page mismatch: {x['id']}")
        require(f[1] >= h[1], f"figure precedes theorem page: {x['id']}")
        if f[1] == h[1] and h[2] in heights and f[2] in heights:
            require(heights[f[2]] <= heights[h[2]] + 2, f"figure anchor above theorem on same page: {x['id']}")
        if f[1] - h[1] > 1:
            distant.append({"id": x["id"], "theorem_page": h[1], "figure_page": f[1]})
    # Limit printed-index parsing to its own pages; the first row may follow the introduction.
    begin = text.find("定理索引（按永久编号）\n")
    end = text.find("术语与人名对照", begin + 1) if begin >= 0 else -1
    require(begin >= 0 and end > begin, "printed index boundary missing")
    rows = re.findall(r"第\s*(\d{3})\s*条\s+([^\n]+?)\s+(\d+)\s*$", text[begin:end], re.M) if end > begin >= 0 else []
    require([r[0] for r in rows] == expected, "printed index numbering mismatch")
    index = {i: (t, int(p)) for i, t, p in rows}
    for x in data:
        row = index.get(x["id"])
        label = labels.get("geo:" + x["id"])
        require(row is not None and label is not None and normalize(row[0]) == normalize(x["name"]) and row[1] == label[1], f"printed index title/page mismatch: {x['id']}")
    glossary = [i for i, p in enumerate(page_text, 1) if "主要术语" in p and "沃罗诺伊胞腔" in p and re.search(r"(?m)^\s*人名对照\s*$", p)]
    require(len(glossary) == 1, "current glossary/name list must fit one page (avoid orphan page)")
    font_rows = re.findall(r"(?m)\s(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", poppler("pdffonts", pdf))
    require(bool(font_rows) and all(embedded == "yes" for embedded, _, _ in font_rows), "unembedded font")
    log_text = log.read_text(encoding="utf-8", errors="replace")
    issues = {"overfull": len(re.findall(r"(?m)^Overfull", log_text)),
              "underfull": len(re.findall(r"(?m)^Underfull", log_text)),
              "missing_character": len(re.findall(r"(?m)^Missing character", log_text)),
              "undefined_references": len(re.findall(r"(?im)^.*(?:undefined (?:references|citations)|(?:reference|citation).*undefined).*$", log_text))}
    require(not (issues["overfull"] or issues["missing_character"] or issues["undefined_references"]), "final TeX log contains overflow, missing character or undefined reference")
    if issues["underfull"]:
        warnings.append(f"{issues['underfull']} underfull box warnings; inspect visually")
    if distant:
        warnings.append("Some long entries have figures more than one logical page after the heading; inspect separately")
    return {"pages": pages, "aux_labels": len(labels), "pdf_destinations": len(dests),
            "printed_index_rows": len(rows), "printed_figures": len(caption_pages),
            "embedded_fonts": sum(x[0] == "yes" for x in font_rows), "font_count": len(font_rows),
            "glossary_pages": glossary, "distant_figures": distant, "log": issues,
            "errors": errors, "warnings": warnings,
            "scope": "PDF structure, index, captions, font embedding and final log; no visual or mathematical sign-off."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("pdf", "aux", "catalog", "log", "output"):
        parser.add_argument("--" + name, required=True, type=Path)
    args = parser.parse_args()
    result = audit(args.pdf, args.aux, args.catalog, args.log)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
