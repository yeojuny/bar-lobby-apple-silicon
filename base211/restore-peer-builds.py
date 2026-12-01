"""Restore only the reviewed Run54/58/60 files. Verified existing files are reused."""
import argparse
import gzip
import hashlib
import io
import json
import os
import secrets
import stat
import zipfile
from contextlib import contextmanager
from pathlib import Path
from urllib.request import ProxyHandler, Request, build_opener

BASE = ("https://raw.githubusercontent.com/yeojuny/bar-lobby-apple-silicon/"
        "d7ca65557495849b4330cf8786717dc149fda9cd/docs/restore-checkpoints/2026-11-04-storage-slim/")
MANIFEST_SHA = "94c0dd6e8e030fb610c5a283a89ad5f56b3bd31b8e80da59285db6d0c89eb222"
SELECTION_SHA = "d497eb1be69a8ff62beead2986b5ac5ecdec96536717e9227c1eb8f881b67129"
DIRECTORY = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


def sha(data):
    return hashlib.sha256(data).hexdigest()


def selection():
    review = Path(__file__).with_name("peer-build-review.json")
    rows = json.loads(review.read_bytes())["verifiedPublicSubset"]["files"]
    if sha(json.dumps(rows, separators=(",", ":")).encode()) != SELECTION_SHA:
        raise ValueError("Reviewed list differs from the pinned selection")
    return rows


def fetch(name, digest):
    opener = build_opener(ProxyHandler({}))
    with opener.open(Request(BASE + name, headers={"User-Agent": "BAR-peer-build-restore"}), timeout=60) as response:
        data = response.read()
    if sha(data) != digest:
        raise ValueError("Digest mismatch for " + name)
    return data


def download(rows):
    manifest = json.loads(fetch("manifest.json", MANIFEST_SHA))
    pins = {r["path"]: r["sha256"] for r in manifest["files"]}
    name = "source-catalog.json.gz"
    needed = {r[4] for r in rows}
    catalog = {r["path"]: r for r in json.loads(gzip.decompress(fetch(name, pins[name])))["files"]
               if r["path"] in needed}
    packs, contents = {}, {}
    try:
        for _, digest, mode, _, record in rows:
            if digest in contents:
                continue
            row = catalog[record]
            if row["mode"] != int(mode, 8) or row["originalSHA256"] != digest:
                raise ValueError("Source entry differs from the reviewed file")
            chunks = []
            for chunk in row["chunks"]:
                name = chunk["pack"]
                if name not in packs:
                    packs[name] = zipfile.ZipFile(io.BytesIO(fetch(name, pins[name])))
                chunks.append(packs[name].read(chunk["member"]))
            data = b"".join(chunks)
            if sha(data) != digest:
                raise ValueError("Source entry failed reconstruction")
            contents[digest] = data
    finally:
        for archive in packs.values():
            archive.close()
    return contents


@contextmanager
def parent_fd(root, path, create):
    fd = os.open(root, DIRECTORY)
    try:
        for part in path.parts[:-1]:
            if create:
                try:
                    os.mkdir(part, dir_fd=fd)
                except FileExistsError:
                    pass
            child = os.open(part, DIRECTORY, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def existing(fd, name, digest, mode):
    try:
        handle = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
    except FileNotFoundError:
        return False
    with os.fdopen(handle, "rb") as f:
        st = os.fstat(f.fileno())
        if (not stat.S_ISREG(st.st_mode) or stat.S_IMODE(st.st_mode) != mode
                or hashlib.file_digest(f, "sha256").hexdigest() != digest):
            raise FileExistsError("Protected existing file differs: " + name)
    return True


def restore(destination, rows, contents):
    destination.mkdir(exist_ok=True)
    created = reused = 0
    for relative, digest, mode_text, _, _ in rows:
        path, mode = Path(relative), int(mode_text, 8)
        with parent_fd(destination, path, create=True) as fd:
            if existing(fd, path.name, digest, mode):
                reused += 1
                continue
            temp = ".restore-peer-" + secrets.token_hex(12)
            handle = os.open(temp, os.O_WRONLY | os.O_EXCL | os.O_CREAT, 0o600, dir_fd=fd)
            try:
                with os.fdopen(handle, "wb") as f:
                    f.write(contents[digest])
                    os.fchmod(f.fileno(), mode)
                try:
                    os.link(temp, path.name, src_dir_fd=fd, dst_dir_fd=fd, follow_symlinks=False)
                    created += 1
                except FileExistsError:
                    if not existing(fd, path.name, digest, mode):
                        raise
                    reused += 1
            finally:
                os.unlink(temp, dir_fd=fd)
    return {"created": created, "reused": reused, "files": len(rows),
            "logicalBytes": sum(len(contents[r[1]]) for r in rows)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", required=True, type=Path,
                        help="Workspace root or scratch directory. Its parent must exist.")
    rows = selection()
    contents = download([r for r in rows if r[3] == "catalog"])
    header = Path(__file__).with_name("gflags_completions.h").read_bytes()
    header_hash = sha(header)
    if {r[1] for r in rows if r[3] == "bundled"} != {header_hash}:
        raise ValueError("Bundled example header does not match the selection")
    contents[header_hash] = header
    print(json.dumps(restore(parser.parse_args().destination, rows, contents)))
