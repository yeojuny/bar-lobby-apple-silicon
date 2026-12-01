#!/usr/bin/env python3
"""Restore the historical BAR macOS reports from an immutable archive commit."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import tempfile
from urllib.parse import quote
from urllib.request import Request, urlopen

REPOSITORY = "yeojuny/bar-lobby-apple-silicon"

def restore(commit, destination):
    if re.fullmatch(r"[0-9a-fA-F]{40}", commit) is None:
        raise ValueError("Use the full archive commit SHA")
    destination = destination.absolute()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(Path(__file__).with_name("manifest.json").read_bytes())
    if manifest.get("format") != 1:
        raise ValueError("Unexpected archive format")
    with tempfile.TemporaryDirectory(prefix=".review-restore-", dir=destination.parent) as temp:
        stage = Path(temp) / "tree"
        stage.mkdir()
        for row in manifest["entries"]:
            relative = PurePosixPath(row["path"])
            archived = PurePosixPath(row["archived_path"])
            if (relative.is_absolute() or ".." in relative.parts or not relative.parts
                    or relative.parts[0] not in ("reports", "artifacts")
                    or archived != PurePosixPath("original") / relative):
                raise ValueError("Invalid archive path")
            url = f"https://raw.githubusercontent.com/{REPOSITORY}/{commit}/{quote(str(archived))}"
            target = stage / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            with urlopen(Request(url, headers={"User-Agent": "BAR-review-archive-restore"}), timeout=45) as response:
                data = response.read(row["bytes"] + 1)
            if len(data) != row["bytes"] or hashlib.sha256(data).hexdigest() != row["sha256"]:
                raise ValueError(f"Size or SHA-256 mismatch for {relative}")
            with target.open("xb") as output:
                output.write(data)
            target.chmod(row["original_mode"])
            ns = row["source_file_mtime_ns"]
            os.utime(target, ns=(ns, ns))
            st = target.stat()
            if st.st_mode & 0o7777 != row["original_mode"] or st.st_mtime_ns != ns:
                raise ValueError(f"Mode or timestamp differs for {relative}")
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(destination)
        stage.rename(destination)
    print(f"Restored {len(manifest['entries'])} reports.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()
    restore(args.commit, args.destination)
