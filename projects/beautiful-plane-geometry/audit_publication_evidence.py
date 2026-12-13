"""Reconcile structured figure evidence against exact current Git blob hashes."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def visual(row):
    value = row.get("visual_review")
    return (value is True or
            (isinstance(value, str) and bool(value.strip()) and
             value.strip().lower() not in {"false", "no", "pending", "none"}) or
            row.get("visual_review_in_round60") is True)


def reconcile(root):
    style = blob(root / "figure-style.tex")
    current = {p.stem: blob(p) for p in sorted((root / "figures").glob("*.tex"))}
    records = {}
    counts = {"manifests": 0, "rows": 0, "matching_compiled_rows": 0,
              "stale_or_unknown_rows": 0, "other_status_rows": 0}
    for path in sorted(root.glob("figure-audit-round*.json")):
        m = re.fullmatch(r"figure-audit-round(\d+)\.json", path.name)
        if not m:
            continue
        n = int(m[1])
        doc = json.loads(path.read_text(encoding="utf-8"))
        rows = doc if isinstance(doc, list) else doc["figures"]
        common = None if isinstance(doc, list) else doc.get("style_blob")
        counts["manifests"] += 1
        for row in rows:
            counts["rows"] += 1
            slug = row["slug"]
            if (slug not in current or row.get("blob") != current[slug] or
                    (row.get("style_blob") or common) != style):
                counts["stale_or_unknown_rows"] += 1
                continue
            if row.get("status") != "compiled":
                counts["other_status_rows"] += 1
                continue
            counts["matching_compiled_rows"] += 1
            record = records.setdefault(slug, {"slug": slug, "blob": current[slug],
                "style_blob": style, "compiled_rounds": set(), "visual_record_rounds": set()})
            record["compiled_rounds"].add(n)
            if visual(row):
                record["visual_record_rounds"].add(n)
    figures = []
    for slug in sorted(records):
        row = records[slug]
        figures.append({**row, "compiled_rounds": sorted(row["compiled_rounds"]),
                        "visual_record_rounds": sorted(row["visual_record_rounds"])})
    missing_compiled = sorted(set(current) - set(records))
    missing_visual = sorted(slug for slug in current if not records.get(slug, {}).get("visual_record_rounds"))
    counts.update(total_figures=len(current), current_compiled_evidence=len(figures),
                  current_visual_evidence=len(current)-len(missing_visual),
                  missing_compiled_evidence=len(missing_compiled), missing_visual_evidence=len(missing_visual))
    return {"style_blob": style, "stats": counts, "figures": figures,
            "missing_compiled": missing_compiled, "missing_visual": missing_visual,
            "scope": "Recorded historical evidence, not a fresh compilation or independent visual sign-off."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--require-all", action="store_true", help="Fail unless 300 figures have both types of evidence.")
    args = parser.parse_args()
    result = reconcile(args.root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["stats"], ensure_ascii=False))
    return int(args.require_all and (result["stats"]["total_figures"] != 300 or
               bool(result["missing_compiled"] or result["missing_visual"])))


if __name__ == "__main__":
    raise SystemExit(main())
