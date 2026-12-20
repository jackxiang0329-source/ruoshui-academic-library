#!/usr/bin/env python3
"""《高等数学（上）期末考试精选500题》的唯一维护入口。"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
PROJECT = Path("mathematics/lecture-notes/gaoshu-upper-final-500")
VENDOR = Path("vendor/elegantbook/4.7")
SERIES = Path("vendor/500-series/series-layout.tex")
TEMPLATE_BLOBS = {
    "elegantbook.cls": "ad8bb9ce1d0669c8846cc90708901b823aedb72e",
    "LICENSE": "22443139013ab40db49fd63c293bd28363c3548b",
}
PARTS = ("01-fill.tex", "02-choice.tex", "03-judgment.tex", "04-calculation.tex", "05-proof.tex")
MANIFEST = "_archive-manifest.json"
SUPPORT = "support.zip"
EDITABLE = ("README.md", "main.tex", "topic-register.tsv", "audit/final-review.tsv", "audit/final-review-round2.md")
INPUTS = ("build_book.py", "problems.tex", SUPPORT, *EDITABLE)
EVIDENCE = {"main.log", "math-regression.txt", "final-review.txt"}
MEMBER_LIMIT = 2400
BYTE_LIMIT = 32 * 1024 * 1024


def fail(message):
    raise SystemExit(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def project_hashes():
    h = {name: digest(ROOT / name) for name in INPUTS}
    for name, expected in TEMPLATE_BLOBS.items():
        payload = (ROOT.parents[2] / VENDOR / name).read_bytes()
        if hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest() != expected:
            fail("共享模板版本不符，请检出仓库指定的 ElegantBook 4.7：" + name)
        h[str(VENDOR / name)] = hashlib.sha256(payload).hexdigest()
    h[str(SERIES)] = digest(ROOT.parents[2] / SERIES)
    return h


def validated_path(name):
    if (not name or "\\" in name or re.search(r"[\x00-\x1f:]", name)
            or any(part in ("", ".", "..") for part in name.split("/"))):
        fail("支持包路径非法：" + repr(name))
    path = PurePosixPath(name)
    if path.is_absolute() or str(path) != name:
        fail("支持包路径非法：" + repr(name))
    return path


def unpack_support(stage):
    with zipfile.ZipFile(ROOT / SUPPORT) as bundle:
        items = bundle.infolist()
        if (len(items) > MEMBER_LIMIT or sum(x.file_size for x in items) > BYTE_LIMIT
                or len(items) != len({x.filename.casefold() for x in items})):
            fail("支持包超限或存在重名成员")
        for info in items:
            validated_path(info.filename)
            if info.is_dir() or stat.S_IFMT(info.external_attr >> 16) not in (0, stat.S_IFREG):
                fail("支持包只允许普通文件：" + info.filename)
        manifest = json.loads(bundle.read(MANIFEST))
        if not isinstance(manifest, dict) or set(manifest) != {x.filename for x in items} - {MANIFEST}:
            fail("支持包清单与成员不一致")
        reserved = set(EDITABLE) | set(PARTS) | {"elegantbook.cls", "README.md", "problems.tex", SUPPORT}
        for name, expected in manifest.items():
            path = validated_path(name)
            if (name in reserved or path.parts[0] in ("generated", "build", "review")
                    or not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected)):
                fail("支持包包含保留路径或无效哈希：" + name)
            body = bundle.read(name)
            if hashlib.sha256(body).hexdigest() != expected:
                fail("支持包成员 SHA-256 不符：" + name)
            file = stage / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(body)
    return len(manifest)


def unpack_problems(stage):
    data = (ROOT / "problems.tex").read_bytes()
    names = tuple(re.findall(rb"(?m)^% BEGIN PART: ([a-z0-9-]+\.tex)\n", data))
    ends = tuple(re.findall(rb"(?m)^% END PART: ([a-z0-9-]+\.tex)\n", data))
    wanted = tuple(name.encode() for name in PARTS)
    if names != wanted or ends != wanted:
        fail("题源分隔标记不完整或次序不符")
    end = -1
    for name in PARTS:
        before = f"% BEGIN PART: {name}\n".encode()
        after = f"% END PART: {name}\n".encode()
        start = data.index(before) + len(before)
        n = data.index(after)
        payload = data[start:n]
        if not end < start < n or not payload.endswith(b"\n"):
            fail("题源区块错位：" + name)
        (stage / name).write_bytes(payload)
        end = n


def materialize(work):
    stage = work / PROJECT
    stage.mkdir(parents=True)
    count = unpack_support(stage)
    unpack_problems(stage)
    for name in EDITABLE:
        dest = stage / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, dest)
    vendor = work / VENDOR
    vendor.mkdir(parents=True)
    for name in TEMPLATE_BLOBS:
        shutil.copyfile(ROOT.parents[2] / VENDOR / name, vendor / name)
    (stage / "elegantbook.cls").symlink_to("../../../vendor/elegantbook/4.7/elegantbook.cls")
    shared = work / SERIES
    shared.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT.parents[2] / SERIES, shared)
    shutil.copyfile(shared, stage / "series-layout.tex")
    return stage, count


def verify_evidence(folder):
    keys = EVIDENCE | {"main.pdf"}
    data = json.loads((folder / "build-result.json").read_text(encoding="utf-8"))
    records = data.get("review_evidence_sha256")
    if data.get("review_candidate") is not True or not isinstance(records, dict) or set(records) != EVIDENCE:
        fail("清单不是完整且成功的审校包")
    targets = {**records, "main.pdf": data.get("pdf_sha256")}
    assert set(targets) == keys
    for name, expected in targets.items():
        if not isinstance(expected, str) or not re.fullmatch(r"[a-f0-9]{64}", expected) or digest(folder / name) != expected:
            fail("审校包 SHA-256 不符：" + name)
    print("审校包字节核对通过：PDF 与 3 份凭证；不代表正式发布。")


def verify_checkout(commit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        fail("--source-commit 需要完整 Git SHA")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    dirty = subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=no", "--", ".", str(ROOT.parents[2] / VENDOR), str(ROOT.parents[2] / SERIES)],
        cwd=ROOT, text=True)
    if head != commit or dirty.strip():
        fail("提交号与干净项目及共享模板不匹配，不能绑定审校包")


def call(stage, *args):
    return subprocess.run([sys.executable, *args], cwd=stage).returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--review", action="store_true", help="全量数学回归、双次原版实编、PDF 验收")
    mode.add_argument("--check", action="store_true", help="在临时工作区校验并合稿，不写源文件")
    mode.add_argument("--sync-topics", action="store_true", help="重算并同步公开考点表")
    mode.add_argument("--unpack", type=Path, metavar="目录", help="导出可单独编译的完整镜像（新目录）")
    mode.add_argument("--verify-evidence", type=Path, metavar="目录", help="只核对已产出审校包")
    parser.add_argument("--source-commit")
    parser.add_argument("--math-jobs", type=int, default=4)
    args = parser.parse_args()
    if not 1 <= args.math_jobs <= 8 or (args.source_commit and not args.review):
        parser.error("无效的回归任务数或提交号参数")
    if args.verify_evidence:
        verify_evidence(args.verify_evidence)
        return
    if args.source_commit:
        verify_checkout(args.source_commit)
    initial = project_hashes()
    build = ROOT / "build"
    build.mkdir(exist_ok=True)
    ignore = build / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n", encoding="utf-8")
    dest = build / "elegantbook"
    if args.review:
        for name in EVIDENCE | {"build-result.json", "main.pdf"}:
            (dest / name).unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(prefix="whole-book-", dir=build) as temp:
        work = Path(temp)
        stage, count = materialize(work)
        print(f"支持包 {count} 件逐文件核验；五类题源已展开。", flush=True)
        if call(stage, "assemble.py"):
            fail("合稿失败，未写回任何源文件")
        compact_topics = ROOT / "topic-register.tsv"
        expanded_topics = stage / "topic-register.tsv"
        if args.sync_topics:
            if project_hashes() != initial:
                fail("同步时输入变动；未写回考点表")
            pending = build / "topic-register.tsv.tmp"
            shutil.copyfile(expanded_topics, pending)
            pending.replace(compact_topics)
            print("考点登记已同步。")
            return
        if compact_topics.read_bytes() != expanded_topics.read_bytes():
            fail("公开考点表的派生列已过期；请先执行 --sync-topics。")
        if args.unpack:
            target = args.unpack.resolve()
            if target.exists():
                fail("导出要求不存在的新目录：" + str(target))
            shutil.copytree(work, target, symlinks=True)
            print("完整镜像已导出：" + str(target / PROJECT))
        elif args.check:
            if call(stage, "assemble.py", "--check") or call(stage, "verify_final_review.py"):
                fail("结构或台账门禁失败")
        else:
            cli = ["build_book.py", "--review", "--math-jobs", str(args.math_jobs)]
            if args.source_commit:
                cli += ["--source-commit", args.source_commit]
            result = call(stage, *cli)
            if project_hashes() != initial:
                fail("构建期间项目输入变动，不保留候选稿")
            if args.source_commit:
                verify_checkout(args.source_commit)
            out = stage / "build/elegantbook"
            dest.mkdir(parents=True, exist_ok=True)
            if result:
                for name in EVIDENCE | {"build-result.json"}:
                    if (out / name).is_file():
                        shutil.copyfile(out / name, dest / name)
                fail("原版审校未通过；只保留诊断，不更新 PDF")
            verify_evidence(out)
            data = json.loads((out / "build-result.json").read_text(encoding="utf-8"))
            data.update(compact_inputs_sha256=initial, archived_files_verified=count)
            for name in EVIDENCE | {"main.pdf"}:
                shutil.copyfile(out / name, dest / name)
            pending = dest / "build-result.json.tmp"
            pending.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            pending.replace(dest / "build-result.json")
            verify_evidence(dest)
            print(f"原版审校稿：{data['pages']} 页；已保留 {len(data['math_script_files'])} 个数学回归脚本的全量结果。")


if __name__ == "__main__":
    main()

