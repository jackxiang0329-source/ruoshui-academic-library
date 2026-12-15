#!/usr/bin/env python3
"""GitHub QA gate: AST-check every Raffoul unittest script and CI registration.

This is a static inventory, NOT test execution or mathematical verification.
No external Python packages or data downloads are required.
"""
from __future__ import annotations
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=ROOT/"scripts"
WORKFLOW=ROOT/".github/workflows/raffoul-strict-qa.yml"
PATTERN=re.compile(r"scripts/(test_raffoul_[A-Za-z0-9_-]+\.py)")


def audit(min_scripts=39,min_methods=1009):
    problems=[]
    source=WORKFLOW.read_text(encoding="utf-8")
    files=sorted(SCRIPTS.glob("test_raffoul_*.py"))
    registered=PATTERN.findall(source)
    names=[x.name for x in files]
    details=[]
    for p in files:
        s=p.read_text(encoding="utf-8")
        try:
            tree=ast.parse(s,filename=str(p))
        except SyntaxError as exc:
            problems.append(f"Syntax error: {p.name}: {exc}")
            continue
        n=0
        for node in tree.body:
            if not isinstance(node,(ast.ClassDef,)):
                continue
            methods=[c.name for c in node.body
                     if isinstance(c,(ast.FunctionDef,ast.AsyncFunctionDef))
                     and c.name.startswith("test_")]
            if len(methods)!=len(set(methods)):
                problems.append(f"Duplicate unittest method in {p.name}/{node.name}")
            n+=len(methods)
        if n==0:
            problems.append(f"Script has no test methods: {p.name}")
        count=registered.count(p.name)
        if count!=3:
            problems.append(f"{p.name} appears {count} times in workflow (expected 3)")
        details.append({"script":p.name,"methods":n,
                        "sha256_12":hashlib.sha256(s.encode()).hexdigest()[:12]})
    for name in set(registered):
        if name not in names:
            problems.append(f"Registered file missing: {name}")
    methods=sum(d["methods"] for d in details)
    if len(files)<min_scripts:
        problems.append(f"Expected >= {min_scripts} scripts, found {len(files)}")
    if methods<min_methods:
        problems.append(f"Expected >= {min_methods} methods, found {methods}")
    return {"scripts":len(files),"method_definitions":methods,
            "registered_unique":len(set(registered)),
            "scope":"Python AST and CI registration only; not runner success",
            "files":details,"issues":problems}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-scripts",type=int,default=39)
    parser.add_argument("--min-methods",type=int,default=1009)
    args=parser.parse_args()
    output=audit(args.min_scripts,args.min_methods)
    print(json.dumps(output,ensure_ascii=False,indent=2))
    return 1 if output["issues"] else 0


if __name__=="__main__":
    sys.exit(main())
