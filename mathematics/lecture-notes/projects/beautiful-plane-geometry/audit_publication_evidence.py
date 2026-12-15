"""Reconcile historical figure evidence against exact current Git blob hashes."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def visual(row):
    # Legacy single visual confirmation does not establish both print modes.
    return (row.get("visual_review") is True or
            row.get("visual_review_in_round60") is True or
            row.get("color_visual_review") is True or
            row.get("grayscale_visual_review") is True)


def reconcile(root):
    style = blob(root / "figure-style.tex")
    current = {p.stem: blob(p) for p in sorted((root / "figures").glob("*.tex"))}
    catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    expected = {x["slug"]: x["id"] for x in catalog if x["figure"]}
    ids = [x["id"] for x in catalog]
    catalog_ok = (len(catalog) == len(expected) == 300 and
                  sorted(ids) == [f"{i:03d}" for i in range(1, 301)] and
                  set(current) == set(expected))
    records = {}
    counts = {"manifests": 0, "rows": 0, "matching_compiled_rows": 0,
              "stale_or_unknown_rows": 0, "other_status_rows": 0}
    for path in sorted(root.glob("figure-audit-round*.json")):
        m = re.fullmatch(r"figure-audit-round(\d+)\.json", path.name)
        if not m:
            continue
        n = int(m[1])
        doc = json.loads(path.read_text(encoding="utf-8"))
        rows = doc if isinstance(doc, list) else doc.get("figures", []) + doc.get("supplemental_figures", [])
        common = None if isinstance(doc, list) else doc.get("shared_style_blob", doc.get("style_blob"))
        dpi = None if isinstance(doc, list) else doc.get("render_dpi")
        counts["manifests"] += 1
        for row in rows:
            counts["rows"] += 1
            slug = row.get("slug")
            if (slug not in current or row.get("blob") != current[slug] or
                    (row.get("style_blob") or common) != style or
                    ("id" in row and row["id"] != expected.get(slug))):
                counts["stale_or_unknown_rows"] += 1
                continue
            compiled = row.get("compiled", row.get("status") == "compiled") is True
            if not compiled:
                counts["other_status_rows"] += 1
                continue
            counts["matching_compiled_rows"] += 1
            record = records.setdefault(slug, {"slug": slug, "blob": current[slug],
                "style_blob": style, "compiled_rounds": set(), "visual_record_rounds": set(),
                "dual_visual_rounds": set()})
            record["compiled_rounds"].add(n)
            if visual(row):
                record["visual_record_rounds"].add(n)
            if (row.get("id") == expected.get(slug) and row.get("rendered") is True and
                    type(row.get("pages")) is int and row["pages"] == 1 and
                    row.get("render_dpi", dpi) == 180 and
                    row.get("color_visual_review") is True and
                    row.get("grayscale_visual_review") is True):
                record["dual_visual_rounds"].add(n)
    figures = []
    for slug in sorted(records):
        row = records[slug]
        figures.append({k: sorted(v) if isinstance(v, set) else v for k, v in row.items()})
    missing_compiled = sorted(set(current) - set(records))
    missing_visual = sorted(slug for slug in current if not records.get(slug, {}).get("visual_record_rounds"))
    missing_dual = sorted(slug for slug in current if not records.get(slug, {}).get("dual_visual_rounds"))
    counts.update(total_figures=len(current), current_compiled_evidence=len(figures),
                  current_visual_evidence=len(current)-len(missing_visual),
                  current_dual_visual_evidence=len(current)-len(missing_dual),
                  missing_compiled_evidence=len(missing_compiled), missing_visual_evidence=len(missing_visual),
                  missing_dual_visual_evidence=len(missing_dual))
    return {"style_blob": style, "stats": counts, "figures": figures,
            "catalog_ok": catalog_ok, "missing_compiled": missing_compiled,
            "missing_visual": missing_visual, "missing_dual_visual": missing_dual,
            "scope": "Historical matching single-page 180 DPI color/grayscale evidence; not a fresh compilation or independent visual sign-off."}


def qualifies(result):
    return result["catalog_ok"] and not result["missing_dual_visual"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--require-all", action="store_true", help="Require all 300 catalog figures to have exact current dual-mode evidence.")
    args = parser.parse_args()
    result = reconcile(args.root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["stats"], ensure_ascii=False))
    return int(args.require_all and not qualifies(result))


if __name__ == "__main__":
    raise SystemExit(main())
