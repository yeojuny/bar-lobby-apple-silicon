#!/usr/bin/env python3
"""Recover the pinned September Mesa source archives."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import urllib.request


def restore_one(root, row):
    relative = Path(row["path"])
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"Invalid recovery path: {relative}")
    target = root / relative
    if target.exists() or target.is_symlink():
        raise FileExistsError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.parent.resolve().is_relative_to(root):
        raise ValueError(f"Recovery parent resolves outside destination: {target.parent}")
    request = urllib.request.Request(row["url"], headers={"User-Agent": "BAR-Mesa-archive-recovery"})
    digest = hashlib.sha256()
    total = 0
    scratch = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix=".mesa-recovery-", delete=False) as output:
            scratch = Path(output.name)
            with urllib.request.urlopen(request, timeout=90) as response:
                while chunk := response.read(1024 * 1024):
                    total += len(chunk)
                    if total > row["bytes"]:
                        raise ValueError(f"Archive exceeds expected size: {row['name']}")
                    digest.update(chunk)
                    output.write(chunk)
        if total != row["bytes"] or digest.hexdigest() != row["sha256"]:
            raise ValueError(f"Archive bytes differ: {row['name']}")
        scratch.chmod(row["mode"])
        os.link(scratch, target)
    finally:
        if scratch is not None:
            scratch.unlink(missing_ok=True)
    return {"name": row["name"], "path": row["path"], "bytes": total, "sha256": digest.hexdigest()}


def main():
    manifest = json.loads(Path(__file__).with_name("manifest.json").read_text())
    rows = {r["name"]: r for r in manifest["archives"]}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--name", choices=sorted(rows), action="append")
    opt = parser.parse_args()
    names = list(dict.fromkeys(opt.name or rows))
    results = [restore_one(opt.destination.resolve(), rows[name]) for name in names]
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
