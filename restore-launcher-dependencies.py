"""Verify recovery parts and restore the BAR launcher dependency tree on macOS."""

import argparse
from collections import Counter
import hashlib
import json
import os
import re
from pathlib import Path, PurePosixPath
import tarfile
import tempfile
from urllib.request import urlopen


def portable_member(member, directory):
    path = PurePosixPath(member.name)
    if path.is_absolute() or ".." in path.parts or not path.parts or path.parts[0] != "node_modules":
        raise ValueError(f"Unexpected archive path: {member.name}")
    if (
        member.type not in {tarfile.REGTYPE, tarfile.DIRTYPE, tarfile.SYMTYPE, tarfile.LNKTYPE}
        or member.uid or member.gid or member.uname or member.gname or member.mode & ~0o777
    ):
        raise ValueError(f"Unexpected archive metadata: {member.name}")
    if member.issym() or member.islnk():
        target = PurePosixPath(member.linkname)
        if target.is_absolute():
            raise ValueError(f"Unexpected link target: {member.name}")
    filtered = tarfile.data_filter(member, directory)
    return filtered.replace(mode=member.mode)


def restore_upstream(work, entry, seen):
    name = entry["path"]
    path = PurePosixPath(name)
    if (
        not path.parts or path.parts[0] != "node_modules" or ".." in path.parts
        or path in seen or entry["mode"] != 0o644 or not 0 < entry["bytes"] <= 1048576
        or not re.fullmatch(r"https://raw\.githubusercontent\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/[0-9a-f]{40}/[A-Za-z0-9_./-]+", entry["url"])
    ):
        raise ValueError("Invalid upstream file entry")
    target = work / path
    if target.parent.resolve() != target.parent or not target.parent.is_dir():
        raise ValueError("Unexpected upstream file parent")
    with urlopen(entry["url"], timeout=30) as download:
        data = download.read(entry["bytes"] + 1)
    if len(data) != entry["bytes"] or hashlib.sha256(data).hexdigest() != entry["sha256"]:
        raise ValueError("Upstream file does not match its pin")
    with target.open("xb") as output:
        output.write(data)
        os.fchmod(output.fileno(), entry["mode"])
    seen.add(path)


def recover(destination):
    package = Path(__file__).resolve().parent
    manifest = json.loads((package / "manifest.json").read_bytes())
    if manifest["version"] != 1:
        raise ValueError("Unsupported manifest version")
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "node_modules"
    if os.path.lexists(target):
        raise ValueError("Destination already contains node_modules")

    with tempfile.TemporaryDirectory(prefix=".launcher-dependencies-", dir=destination) as folder:
        work = Path(folder)
        temporary_archive = work / "dependencies.tar.gz"
        digest = hashlib.sha256()
        size = 0
        with temporary_archive.open("wb") as archive:
            for index, part in enumerate(manifest["parts"], 1):
                expected = f"dependencies-part-{index:02}.bin"
                if part["path"] != expected:
                    raise ValueError("Unexpected recovery part name or order")
                data = (package / expected).read_bytes()
                if len(data) != part["bytes"] or hashlib.sha256(data).hexdigest() != part["sha256"]:
                    raise ValueError(f"Recovery part failed verification: {expected}")
                digest.update(data)
                archive.write(data)
                size += len(data)

        guide = manifest["archive"]
        if size != guide["bytes"] or digest.hexdigest() != guide["sha256"]:
            raise ValueError("Combined archive failed verification")

        counts = Counter()
        seen = set()

        def tracked_members(archive):
            for member in archive:
                key = PurePosixPath(member.name)
                if key in seen:
                    raise ValueError(f"Duplicate archive entry: {member.name}")
                seen.add(key)
                counts[member.type] += 1
                yield member

        with tarfile.open(temporary_archive, "r:gz") as archive:
            archive.extractall(work, members=tracked_members(archive), filter=portable_member)

        expected = {
            tarfile.REGTYPE: guide["regularFiles"], tarfile.DIRTYPE: guide["directories"],
            tarfile.SYMTYPE: guide["symbolicLinks"], tarfile.LNKTYPE: guide["hardLinks"],
        }
        if counts != expected:
            raise ValueError("Restored entry counts differ from the manifest")
        for entry in manifest["externalFiles"]:
            restore_upstream(work.resolve(), entry, seen)
        if os.path.lexists(target):
            raise ValueError("Destination already contains node_modules")
        (work / "node_modules").rename(target)
    print(f"Restored {len(seen)} entries into node_modules")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()
    recover(args.destination)
