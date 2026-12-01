#!/usr/bin/env python3
"""Recreate the archived reports for a supplied historical checkout path."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile
from urllib.parse import quote, quote_from_bytes
from urllib.request import ProxyHandler, Request, build_opener

REPOSITORY = "yeojuny/bar-lobby-apple-silicon"

def reverse_changes(data, steps, source):
    replacement = {"R": b"${PROJECT_ROOT}", "U": b"${PROJECT_ROOT}", "E": b"${PROJECT_ROOT}", "RS": b"", "open": b"", "imgopen": b"", "link": b" (project path `", "linkangle": b" (project path `", "end": b"`)", "endangle": b"`)"}
    original = {"R": source, "U": quote_from_bytes(source, safe="").encode(), "E": source.replace(b"/", b"\\/"), "RS": source + b"/", "open": b"[", "imgopen": b"![", "link": b"](", "linkangle": b"](<", "end": b")", "endangle": b">)"}
    cursor = 0
    result = bytearray()
    for offset, operation in steps:
        if operation not in replacement or type(offset) is not int or offset < cursor or offset > len(data):
            raise ValueError("Invalid restoration offset or operation")
        token = replacement[operation]
        if data[offset:offset + len(token)] != token:
            raise ValueError("The normalized report differs at a recorded operation")
        result.extend(data[cursor:offset])
        result.extend(original[operation])
        cursor = offset + len(token)
    result.extend(data[cursor:])
    return bytes(result)

def restore(commit, destination, project_root, private_catalog):
    if not re.fullmatch(r"[0-9a-fA-F]{40}", commit):
        raise ValueError("Supply the full immutable commit SHA")
    if not project_root.startswith("/") or project_root == "/" or project_root.endswith("/") or "\x00" in project_root:
        raise ValueError("Supply the historical absolute checkout text without a trailing slash")
    destination = destination.absolute()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(Path(__file__).with_name("manifest.json").read_bytes())
    if manifest["format"] != 1:
        raise ValueError("Unexpected archive format")
    expected = None
    if private_catalog:
        expected = {row["path"]: row for row in json.loads(private_catalog.read_bytes())["originals"]}
        if set(expected) != {row["path"] for row in manifest["documents"]}:
            raise ValueError("Private verification catalog does not match the archive")
    opener = build_opener(ProxyHandler({}))
    with tempfile.TemporaryDirectory(prefix=".normalized-review-restore-", dir=destination.parent) as work:
        stage = Path(work) / "tree"
        stage.mkdir()
        for row in manifest["documents"]:
            path = PurePosixPath(row["path"])
            if path.is_absolute() or ".." in path.parts or not path.parts or path.parts[0] not in ("artifacts", "reports"):
                raise ValueError("Unsafe report path")
            url = f"https://raw.githubusercontent.com/{REPOSITORY}/{commit}/normalized/{quote(str(path))}"
            with opener.open(Request(url, headers={"User-Agent": "BAR-review-archive-restore"}), timeout=45) as response:
                normalized = response.read(row["normalized_bytes"] + 1)
            if len(normalized) != row["normalized_bytes"] or hashlib.sha256(normalized).hexdigest() != row["normalized_sha256"]:
                raise ValueError("Normalized report does not match the public catalog")
            result = reverse_changes(normalized, row["steps"], project_root.encode("utf-8"))
            if expected is not None and (hashlib.sha256(result).hexdigest() != expected[row["path"]]["sha256"] or len(result) != expected[row["path"]]["bytes"]):
                raise ValueError("The supplied checkout path did not reproduce an original hash")
            target = stage / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as out:
                out.write(result)
            target.chmod(row["mode"])
            ns = row["original_mtime_ns"]
            os.utime(target, ns=(ns, ns))
            st = target.stat()
            if stat.S_IMODE(st.st_mode) != row["mode"] or st.st_mtime_ns != ns:
                raise ValueError("Destination did not preserve file mode or modification time")
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(destination)
        stage.rename(destination)
    print(f"Recreated {len(manifest['documents'])} reports." + (" Verified against the private original hashes." if expected is not None else " Original hashes were not checked."))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--verify-originals", type=Path)
    opt = parser.parse_args()
    restore(opt.commit, opt.destination, opt.project_root, opt.verify_originals)
