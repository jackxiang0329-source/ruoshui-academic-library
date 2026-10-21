#!/usr/bin/env python3
"""Import round-N archive created in ChatGPT into this book's source tree.

Usage:
 python sync_from_archive.py /path/to/round7-source.zip --include-figures
The archive is an input, not committed to Git. Existing project files are not overwritten
unless --force is supplied. Verify source paths before executing.
"""
from __future__ import annotations
import argparse
from pathlib import Path
from zipfile import ZipFile

def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument("archive",type=Path)
    ap.add_argument("--include-figures",action="store_true")
    ap.add_argument("--force",action="store_true")
    args=ap.parse_args()
    root=Path(__file__).resolve().parent
    count=0
    with ZipFile(args.archive) as archive:
        for info in archive.infolist():
            if info.is_dir(): continue
            parts=Path(info.filename).parts
            if len(parts)<2 or parts[0].startswith("__MACOSX"): continue
            rel=Path(*parts[1:])  # archive contains a top-level project directory
            if ".." in rel.parts or rel.is_absolute(): continue
            if rel.parts[0]=="figures":
                if not args.include_figures: continue
                if rel.suffix.lower()!=".pdf": continue
            else:
                if rel.parts[0]=="chapters" and rel.suffix==".tex": pass
                elif len(rel.parts)==1 and (rel.suffix in {".tex",".cls",".sh",".bat",".py"}): pass
                else: continue
            dst=root/rel
            if dst.exists() and not args.force: continue
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(archive.read(info))
            count+=1
    print(f"Imported {count} files into {root}. Run XeLaTeX only when all figures are available.")

if __name__=="__main__": main()
