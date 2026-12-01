#!/usr/bin/env python3
"""Restore the historical Run96 input comparison tree into a new directory."""

import argparse
import gzip
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import urllib.parse
import urllib.request
import zipfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fetch(base, name, digest=None):
    url = base.rstrip("/") + "/" + urllib.parse.quote(name, safe="/")
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "BAR-Run96-recovery"})
            with urllib.request.urlopen(req, timeout=35) as response:
                data = response.read()
            if digest and sha(data) != digest:
                raise ValueError(f"Hash mismatch for {name}")
            return data
        except (OSError, ValueError):
            if attempt == 2:
                raise


def safe_path(root, relative):
    p = PurePosixPath(relative)
    if p.is_absolute() or ".." in p.parts or not p.parts:
        raise ValueError(f"Invalid layout path {relative!r}")
    return root.joinpath(*p.parts)


def restore(workspace, dest, layout, read_new, read_prior):
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(dest)
    dest.mkdir(parents=True)
    for name, mode in layout["directories"]:
        if name:
            safe_path(dest, name).mkdir()
    counts = {"canonical": 0, "prior": 0, "payload": 0, "link": 0}
    packs = {}
    for record in layout["files"]:
        name, mode, size, digest, method = record[:5]
        target = safe_path(dest, name)
        if method == "canonical":
            source, path = name.split("/", 1)
            data = safe_path(workspace / layout["canonical"][source], path).read_bytes()
        elif method == "payload":
            data = read_new("payload/" + name, digest)
        else:
            assert method == "prior"
            pieces = []
            for pack, member, member_digest in record[5]:
                if pack not in packs:
                    packs[pack] = zipfile.ZipFile(io.BytesIO(read_prior(pack, layout["priorPacks"][pack])))
                raw = packs[pack].read(member)
                if sha(raw) != member_digest:
                    raise ValueError(f"Bad chunk for {name}")
                pieces.append(raw)
            data = b"".join(pieces)
        if len(data) != size or sha(data) != digest:
            raise ValueError(f"Wrong input bytes for {name}")
        with target.open("xb") as output:
            output.write(data)
        target.chmod(mode)
        counts[method] += 1
    for name, mode, target in layout["links"]:
        os.symlink(target, safe_path(dest, name))
        counts["link"] += 1
    for name, mode in reversed(layout["directories"]):
        (safe_path(dest, name) if name else dest).chmod(mode)
    return counts


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--workspace", required=True, type=Path)
    args.add_argument("--destination", required=True, type=Path)
    args.add_argument("--checkpoint-url", help="Pinned raw URL of the new checkpoint")
    opt = args.parse_args()
    here = Path(__file__).resolve().parent

    def read_new(name, digest=None):
        if opt.checkpoint_url:
            return fetch(opt.checkpoint_url, name, digest)
        data = (here / name).read_bytes()
        if digest and sha(data) != digest:
            raise ValueError(f"Hash mismatch for {name}")
        return data

    layout = json.loads(gzip.decompress(read_new("layout.json.gz")))

    def read_prior(name, digest):
        return fetch(layout["priorURL"], name, digest)

    print(json.dumps(restore(opt.workspace.resolve(), opt.destination, layout, read_new, read_prior)))


if __name__ == "__main__":
    main()
