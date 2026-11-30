#!/usr/bin/env python3
"""Verify non-destructive Polya--Szego chapter consolidation (source-level only)."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
M = json.loads((ROOT / "qa_consolidation_manifest.json").read_text(encoding="utf-8"))

def blob_sha(payload: bytes) -> str:
    header = b"blob " + str(len(payload)).encode("ascii") + b"\0"
    return hashlib.sha1(header + payload).hexdigest()

def source_path(relative: str) -> Path:
    return ROOT / relative

def check_sections(group: str, detail: dict) -> None:
    path = source_path(detail["path"])
    assert path.is_file(), f"Missing merged source: {path}"
    payload = path.read_bytes()
    pattern = re.compile(
        rb"(?m)^% BEGIN ORIGINAL ([A-Za-z0-9_]+\.tex) BLOB ([0-9a-f]{40})\r?\n"
        rb"(.*?)^% END ORIGINAL \1\r?\n", re.DOTALL | re.MULTILINE
    )
    fragments = list(pattern.finditer(payload))
    expected = detail["parts"]
    assert len(fragments) == len(expected), (group, len(fragments), len(expected))
    for match, item in zip(fragments, expected):
        name = match.group(1).decode("ascii")
        sha = match.group(2).decode("ascii")
        text_bytes = match.group(3)
        assert name == item["name"] and sha == item["sha"], (group, name, sha)
        original = text_bytes[: item["size"]]
        assert text_bytes[item["size"] :] in (b"", b"\n"), (group, name, "unexpected suffix")
        assert len(original) == item["size"], (group, name, "truncated")
        assert blob_sha(original) == sha, (group, name, "content drift")
        old = path.parent / name
        assert not old.exists(), f"Old fragment still present: {old}"

def check_frontmatter() -> None:
    """Validate nine archived original Git blobs across all three editions."""
    archives = M["frontmatter_archives"]
    assert len(archives) == 3
    for group in archives:
        target = source_path(group["path"])
        assert target.is_file(), f"Missing archive: {target}"
        data = target.read_bytes()
        cursor = 0
        assert len(group["sources"]) == 3
        for source in group["sources"]:
            name, sha = source["name"], source["sha"]
            begin = f"% BEGIN POLYA FRONTMATTER {name} BLOB {sha}\\n".replace("\\n", "\n").encode("utf-8")
            end = f"% END POLYA FRONTMATTER {name}\\n".replace("\\n", "\n").encode("utf-8")
            assert data.count(begin) == data.count(end) == 1, (target, name, "marker")
            a = data.find(begin, cursor)
            assert a >= cursor, (target, name, "order")
            a += len(begin)
            b = data.find(end, a)
            assert b >= a, (target, name, "truncated")
            assert blob_sha(data[a:b]) == sha, (target, name, "source changed")
            if "size" in source:
                assert len(data[a:b]) == source["size"], (target, name, "byte length changed")
            assert not (target.parent / name).exists(), (target, name, "obsolete file")
            cursor = b + len(end)

def inputs(path: Path):
    return re.findall(r"(?m)^\s*\\input\{([^}]+)\}", path.read_text(encoding="utf-8"))

def check_driver(dirname: str, expected_count: int) -> list[str]:
    driver = ROOT / dirname / ("content_all.tex" if dirname == "合订本" else "content.tex")
    refs = inputs(driver)
    assert len(refs) == expected_count, (driver, len(refs), expected_count)
    for ref in refs:
        target = ROOT / dirname / ref
        assert target.is_file(), f"Dangling TeX input: {driver}: {ref}"
    return refs

def main() -> None:
    assert len(M["consolidated"]) == 9, "Expected nine consolidated topic/body sources"
    assert sum(len(group["parts"]) for group in M["consolidated"].values()) == 41, "Expected 41 historical source fragments"
    assert len(M["deduplicated"]) == 22, "Expected 22 verified duplicated files"
    check_frontmatter()
    for key, details in M["consolidated"].items():
        check_sections(key, details)
    for item in M["deduplicated"]:
        assert not source_path(item["path"]).exists(), item["path"]
        canonical = source_path(item["canonical"])
        assert canonical.is_file(), f"Missing canonical source: {canonical}"
        if not canonical.stem.endswith("_sections"):
            assert blob_sha(canonical.read_bytes()) == item["original_sha"], item["path"]
    shared = M["exact_shared_files"]
    assert len(shared) == 7
    for item in shared:
        assert not source_path(item["path"]).exists(), item["path"]
        canonical = source_path(item["canonical"])
        raw = canonical.read_bytes()
        assert len(raw) == item["size"] and blob_sha(raw) == item["sha"], item["path"]
        edition = item["path"].split("/")[0]
        if item["path"].endswith(".tex"):
            assert "../" + item["canonical"] in inputs(ROOT / edition / "content.tex")
        else:
            masters = list((ROOT / edition).glob("数学分析中的问题与定理*.tex"))
            assert len(masters) == 1
            command = "cover" if item["path"].endswith(".jpg") else "logo"
            expected = "\\" + command + "{../" + item["canonical"] + "}"
            assert expected in masters[0].read_text(encoding="utf-8"), item["path"]
    print("PASS: 7 exact shared chapter/image copies removed; canonical SHA and live paths verified.")
    refs_all = check_driver("合订本", 21)
    assert refs_all[0] == "chapters/frontmatter-combined.tex", refs_all[0]
    for old in ("frontmatter", "translator", "preface"):
        assert f"chapters/{old}.tex" not in refs_all, old
    refs_one = check_driver("第一册", 8)
    refs_two = check_driver("第二册", 14)
    for topic in ("p1", "p2", "p3"):
        assert refs_all.count("chapters/" + topic + "_body.tex") == 1, topic
        assert refs_one.count("chapters/" + topic + "_body.tex") == 1, topic
    for target in ("pIV_sections", "pV_sections", "pVIII_sections"):
        assert refs_all.count("chapters/" + target + ".tex") == 1, target
        assert refs_two.count("../合订本/chapters/" + target + ".tex") == 1, target
    for part in M["deduplicated"]:
        old = "chapters/" + Path(part["path"]).name
        driver_refs = refs_two if part["path"].startswith("第二册/") else refs_one
        assert old not in driver_refs, f"Deleted fragment still imported: {old}"
    print("PASS: 41 source fragments in 9 consolidated files, 22 duplicated copies removed;")
    print("      all three edition import graphs resolve; original Git blob SHA-1 verified.")
    print("PASS: nine original frontmatter Git blobs across three editions verified.")
    print("LIMIT: XeLaTeX and PDF page-by-page review are NOT covered.")

if __name__ == "__main__":
    main()
