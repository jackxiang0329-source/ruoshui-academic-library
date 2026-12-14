"""Regression of publication evidence schema and strict release gate."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from audit_publication_evidence import blob, reconcile, qualifies


def run():
    checks = 0
    def ck(ok):
        nonlocal checks
        assert ok
        checks += 1
    with TemporaryDirectory() as temp:
        root = Path(temp)
        (root / "figures").mkdir()
        (root / "figure-style.tex").write_bytes(b"style\n")
        style = blob(root / "figure-style.tex")
        catalog, rows = [], []
        for n in range(1, 301):
            slug, id_ = f"figure{n}", f"{n:03d}"
            source = root / "figures" / (slug + ".tex")
            source.write_text(slug, encoding="utf-8")
            catalog.append(dict(id=id_, slug=slug, figure=True))
            rows.append(dict(id=id_, slug=slug, blob=blob(source), compiled=True, rendered=True,
                             pages=1, color_visual_review=True, grayscale_visual_review=True))
        (root / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")
        manifest = root / "figure-audit-round141.json"
        supplement = root / "figure-audit-round198.json"
        def write(path, data):
            path.write_text(json.dumps(data), encoding="utf-8")
        def audit(primary=rows, extra=None, common=style, dpi=180):
            write(manifest, dict(shared_style_blob=common, render_dpi=dpi, figures=primary))
            supplement.unlink(missing_ok=True)
            if extra is not None:
                write(supplement, dict(shared_style_blob=style, render_dpi=180,
                                       figures=[], supplemental_figures=[extra]))
            return reconcile(root)
        result = audit()
        ck(qualifies(result)); ck(result["stats"]["current_dual_visual_evidence"] == 300)
        for field, value in [("blob", "wrong"), ("compiled", False), ("rendered", False),
                             ("pages", 2), ("pages", True), ("color_visual_review", False),
                             ("grayscale_visual_review", "true"), ("id", "002")]:
            changed = [dict(rows[0], **{field: value})] + rows[1:]
            result = audit(changed)
            ck(not qualifies(result)); ck(result["missing_dual_visual"] == ["figure1"])
        for value in [72, None]:
            ck(not qualifies(audit(dpi=value)))
        ck(not qualifies(audit(common="wrong")))
        missing = [dict(rows[0], color_visual_review=False)] + rows[1:]
        ck(not qualifies(audit(missing))); ck(qualifies(audit(missing, rows[0])))
        ck(not qualifies(audit(missing, dict(rows[0], blob="wrong"))))
        ck(not qualifies(audit(missing, dict(rows[0], grayscale_visual_review=False))))
        legacy = dict(slug="figure1", blob=rows[0]["blob"], style_blob=style,
                      status="compiled", visual_review=True)
        result = audit([legacy] + rows[1:])
        ck(result["stats"]["current_compiled_evidence"] == 300)
        ck(result["stats"]["current_visual_evidence"] == 300)
        ck(not qualifies(result))
        extra_file = root / "figures" / "extra.tex"
        extra_file.write_bytes(b"unexpected")
        ck(not qualifies(audit())); extra_file.unlink()
        (root / "figures" / "figure1.tex").write_bytes(b"changed")
        ck(not qualifies(audit()))
    print(f"Publication evidence regression: {checks} checks passed")


if __name__ == "__main__":
    run()
