"""Recreate the historical directory layout beneath a chosen destination (macOS/Linux)."""
import argparse
import gzip
import os
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--destination", type=Path, required=True)
args = parser.parse_args()
listing = Path(__file__).with_name("directories.txt.gz")
paths = gzip.decompress(listing.read_bytes()).decode().splitlines()
flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
args.destination.mkdir(exist_ok=True)
base = os.open(args.destination, flags)
try:
    for name in paths:
        rel = Path(name)
        if rel.is_absolute() or ".." in rel.parts or rel.parts[0] != "build":
            raise ValueError("Unexpected directory entry")
        fd = os.dup(base)
        try:
            for part in rel.parts:
                made = False
                try:
                    os.mkdir(part, 0o755, dir_fd=fd)
                    made = True
                except FileExistsError:
                    pass
                child = os.open(part, flags, dir_fd=fd)
                os.close(fd)
                fd = child
                if made:
                    os.fchmod(fd, 0o755)
        finally:
            os.close(fd)
finally:
    os.close(base)
print("Verified", len(paths), "historical directories")
