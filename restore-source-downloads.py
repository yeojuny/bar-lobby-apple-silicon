"""Restore pinned historical BAR source downloads without extracting them."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import stat
import subprocess

COMMIT = r"[0-9a-f]{40}"
REPOSITORY = r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
URL = re.compile(
    rf"https://(?:codeload\.github\.com/{REPOSITORY}/tar\.gz/{COMMIT}|"
    rf"api\.github\.com/repos/{REPOSITORY}/tarball/{COMMIT}|"
    rf"gitlab\.freedesktop\.org/api/v4/projects/mesa%2Fmesa/repository/archive\.tar\.gz\?sha={COMMIT})"
)
DIRECTORY = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


def read_manifest():
    manifest = json.loads(Path(__file__).with_name("manifest.json").read_bytes())
    if manifest["version"] != 1:
        raise ValueError("Unsupported manifest version")
    paths = set()
    for entry in manifest["archives"]:
        name = entry["path"]
        path = PurePosixPath(name)
        if (
            not re.fullmatch(r"artifacts/runtime/(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.tar\.gz", name)
            or {"..", "."}.intersection(name.split("/"))
            or not URL.fullmatch(entry["url"])
            or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])
            or entry["mode"] != 0o644
            or entry["bytes"] <= 0
            or path in paths
        ):
            raise ValueError(f"Invalid archive entry: {name}")
        paths.add(path)
    return manifest["archives"]


@contextmanager
def archive_directory(destination, parent):
    folder = os.open(destination, DIRECTORY)
    try:
        for part in parent.parts:
            try:
                os.mkdir(part, dir_fd=folder)
            except FileExistsError:
                pass
            child = os.open(part, DIRECTORY, dir_fd=folder)
            os.close(folder)
            folder = child
        yield folder
    finally:
        os.close(folder)


def verify_existing(folder, name, entry):
    try:
        descriptor = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=folder)
    except FileNotFoundError:
        return False
    with os.fdopen(descriptor, "rb") as stream:
        status = os.fstat(stream.fileno())
        if (
            stat.S_ISREG(status.st_mode)
            and status.st_size == entry["bytes"]
            and stat.S_IMODE(status.st_mode) == entry["mode"]
            and hashlib.file_digest(stream, "sha256").hexdigest() == entry["sha256"]
        ):
            return True
    raise ValueError(f"Conflicting file: {entry['path']}")


def download(entry, stream):
    command = [
        "curl", "--disable", "--fail", "--silent", "--show-error", "--location",
        "--proto", "=https", "--proto-redir", "=https", "--connect-timeout", "20",
        "--max-time", "240", entry["url"],
    ]
    digest = hashlib.sha256()
    length = 0
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        try:
            while block := process.stdout.read(1024 * 1024):
                length += len(block)
                if length > entry["bytes"]:
                    raise ValueError(f"Unexpected size: {entry['path']}")
                digest.update(block)
                stream.write(block)
            if process.wait() != 0:
                raise ValueError(f"Download failed: {entry['path']}")
        finally:
            if process.poll() is None:
                process.kill()
    if length != entry["bytes"] or digest.hexdigest() != entry["sha256"]:
        raise ValueError(f"Download does not match the pinned bytes: {entry['path']}")


def restore(destination, entry):
    relative = PurePosixPath(entry["path"])
    with archive_directory(destination, relative.parent) as folder:
        if verify_existing(folder, relative.name, entry):
            return "verified existing"
        pending = ".source-recovery-" + secrets.token_hex(12)
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
        descriptor = os.open(pending, flags, 0o600, dir_fd=folder)
        try:
            with os.fdopen(descriptor, "wb") as stream:
                download(entry, stream)
                stream.flush()
                os.fchmod(stream.fileno(), entry["mode"])
                os.fsync(stream.fileno())
            try:
                os.link(pending, relative.name, src_dir_fd=folder, dst_dir_fd=folder, follow_symlinks=False)
            except FileExistsError:
                if verify_existing(folder, relative.name, entry):
                    return "verified existing"
                raise
            return "restored"
        finally:
            os.unlink(pending, dir_fd=folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--only", action="append", metavar="RELATIVE_PATH", help="Select a manifest path. Repeat to select several.")
    args = parser.parse_args()
    entries = read_manifest()
    if args.only:
        requested = set(args.only)
        entries = [entry for entry in entries if entry["path"] in requested]
        if {entry["path"] for entry in entries} != requested:
            parser.error("Each selection must be a project-relative path from the manifest")
    args.destination.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(max_workers=4) as workers:
        tasks = [workers.submit(restore, args.destination, entry) for entry in entries]
        for task, entry in zip(tasks, entries):
            try:
                print(f"{task.result():17} {entry['path']}", flush=True)
            except (OSError, ValueError) as error:
                parser.exit(1, f"{error}\n")
    print(f"Verified {len(entries)} archives ({sum(entry['bytes'] for entry in entries)} bytes)")


if __name__ == "__main__":
    main()
