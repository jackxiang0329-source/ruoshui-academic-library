#!/usr/bin/env python3
"""校验源PDF提取的481幅PNG与SHA-256溯源清单，禁止旧图混入成书。"""
import hashlib
import json
from pathlib import Path
import struct

from extract_figures import CLIPS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
MANIFEST = OUT / "source_manifest.json"


def sha256(file):
    obj = hashlib.sha256()
    with file.open("rb") as src:
        for part in iter(lambda: src.read(1024 * 1024), b""):
            obj.update(part)
    return obj.hexdigest()


def main():
    if not MANIFEST.is_file():
        raise SystemExit("缺失图片来源清单 figures/source_manifest.json；需重新从经授权的原PDF完整提取")
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    source_sha = "ad4b1c374a8e47676c1e4c73338dea076d72761c21b4003c5bb4f544119a2473"
    if data.get("original_pdf_sha256") != source_sha or data.get("original_pdf_pages") != 347:
        raise SystemExit("图像清单的原书SHA-256或347页基线不匹配")
    figures = data.get("figures", {})
    if data.get("complete") is not True or len(figures) != 481 or set(figures) != set(CLIPS):
        raise SystemExit("清单未覆盖全部481组原图，或存在多余/缺失图号")
    existing = {f.name for f in OUT.glob("fig-*.png")}
    expected = {f"fig-{fid}.png" for fid in CLIPS}
    if existing != expected:
        raise SystemExit(f"PNG文件清单不同：缺{len(expected-existing)}，多{len(existing-expected)}")
    for fid, box in CLIPS.items():
        item = figures[fid]
        png = OUT / f"fig-{fid}.png"
        if item["page"] != box[0] or item["rect"] != list(box[1:]):
            raise SystemExit(f"{fid}: PNG提取坐标与现有六批审校源码不同")
        if item["file"] != png.name or sha256(png) != item["sha256"]:
            raise SystemExit(f"{fid}: PNG内容与原PDF来源清单SHA-256不符")
        with png.open("rb") as f:
            header = f.read(24)
        if len(header) != 24 or not header.startswith(b"\x89PNG\r\n\x1a\n"):
            raise SystemExit(f"{fid}: 非PNG格式")
        w, h = struct.unpack(">II", header[16:24])
        if (w, h) != (item["width"], item["height"]) or w < 150 or h < 40:
            raise SystemExit(f"{fid}: 图像分辨率与来源清单不一致")
    print("PASS：481/481幅PNG与347页原书、裁切坐标及独立SHA-256清单匹配")


if __name__ == "__main__":
    main()
