"""Restore selected historical build text and links into a new, isolated directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import tempfile
import zipfile

TOKEN = re.compile(rb'@@BAR_PEER_PATH_([A-Z0-9_]+)@@')
DIGEST = re.compile(r'[a-f0-9]{64}\Z')


def safe_name(name):
    path = PurePosixPath(name)
    if not name or name != str(path) or path.is_absolute() or ".." in path.parts or "\\" in name:
        raise ValueError("Unsafe relative path in manifest")
    return path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, default=Path(__file__).with_name("peer-build-text.zip"))
    p.add_argument("--destination", type=Path, required=True, help="new directory below an existing parent")
    p.add_argument("--checkout", type=Path, help="checkout location to encode in recorded file contents")
    p.add_argument("--system-root", type=Path, help="base of the restored platform and package directories")
    p.add_argument("--home", type=Path, help="home directory to encode in recorded file contents")
    p.add_argument("--profile", type=Path, help="optional local JSON of additional parameter definitions")
    p.add_argument("--set", action="append", default=[], metavar="KEY=ABSOLUTE_PATH")
    p.add_argument("--only", action="append", default=[], metavar="ARCHIVE_RELATIVE_PATH", help="select a single file or link, repeatable")
    a = p.parse_args()
    destination = a.destination.expanduser()
    if not destination.name or destination.is_symlink() or destination.exists() or not destination.parent.is_dir():
        p.error("destination must be new, with an existing parent directory")
    manual = {}
    for item in a.set:
        key, sep, value = item.partition("=")
        if not sep or key in manual:
            p.error("invalid or duplicate --set")
        manual[key] = value
    with zipfile.ZipFile(a.archive) as z:
        info = z.infolist()
        if len(info) != len(set(x.filename for x in info)):
            p.error("duplicate ZIP entries")
        manifest = json.loads(z.read("manifest.json"))
        if manifest["schema"] != 1:
            p.error("unsupported schema")
        rows = manifest["entries"]
        catalog = {r["path"]: r for r in rows}
        if len(catalog) != len(rows):
            p.error("duplicate catalog path")
        if set(z.namelist()) != {"manifest.json"} | {"objects/" + r["object"] for r in rows}:
            p.error("ZIP members differ from catalog")
        params = dict(manifest["public_defaults"])
        system_params = {}
        if a.system_root:
            # Rebase conventional directories onto the explicitly supplied
            # platform tree. Individual parameters can override that layout.
            base = a.system_root.expanduser().resolve()
            if "PLATFORM_ROOT" in manifest["parameters"]:
                system_params["PLATFORM_ROOT"] = str(base)
            relative_layout = {"HOMEBREW": ("opt", "homebrew"), "LOCAL_PREFIX": ("usr", "local"),
                               "ANACONDA": ("opt", "anaconda3"),
                               "COMMAND_LINE_TOOLS": ("Library", "Developer", "CommandLineTools"),
                               "XCODE_DEVELOPER": ("Applications", "Xcode.app", "Contents", "Developer")}
            names = ("usr", "bin", "dev", "etc", "lib", "lib32", "lib64", "opt", "sbin", "sw",
                     "var", "private", "tmp", "System", "Applications", "Library", "Network",
                     "Volumes", "run", "proc", "mnt", "media", "cores", "boot", "nix")
            relative_layout.update({"POSIX_" + name.upper(): (name,) for name in names})
            system_params.update({key: str(base.joinpath(*parts)) for key, parts in relative_layout.items()
                           if key in manifest["parameters"]})
        for key, v in (("CHECKOUT", a.checkout), ("HOME", a.home)):
            if v is not None:
                params[key] = str(v.expanduser().absolute())
        params.update({k:v for k,v in manual.items() if k in {"HOME","CHECKOUT"}})
        if a.profile:
            profile = json.loads(a.profile.read_bytes())
            for key, spec in profile.items():
                if set(spec) == {"absolute"}:
                    params[key] = spec["absolute"]
                elif set(spec) == {"base", "relative"} and spec["base"] in {"CHECKOUT", "HOME"}:
                    if spec["base"] in params:
                        params[key] = str(Path(params[spec["base"]]) / safe_name(spec["relative"]))
                else:
                    p.error("invalid profile entry")
        params.update(system_params)
        params.update(manual)
        if any(k not in manifest["parameters"] for k in params):
            p.error("unknown path parameter")
        if any(not os.path.isabs(v) or "\x00" in v or "\n" in v or "\r" in v for v in params.values()):
            p.error("expected absolute single-line path parameter values")
        if a.only:
            if not set(a.only) <= set(catalog):p.error("unknown selected path")
            rows = [catalog[k] for k in dict.fromkeys(a.only)]
        needed = set().union(*(r["fields"] for r in rows))
        missing = sorted(needed - set(params))
        if missing:
            p.error("provide missing paths through --set or --profile: " + ", ".join(missing))
        base = Path(tempfile.mkdtemp(prefix=".peer-text-", dir=destination.parent))
        try:
            links = []
            all_paths = {safe_name(r["path"]) for r in rows}
            if any(parent in all_paths for path in all_paths for parent in path.parents):
                p.error("overlapping destination paths")
            for r in rows:
                rel = safe_name(r["path"])
                key = r["object"]
                if not DIGEST.fullmatch(key):p.error("invalid object ID")
                raw = z.read("objects/" + key)
                if hashlib.sha256(raw).hexdigest() != key:p.error("object verification failed")
                fields = {k.decode() for k in TOKEN.findall(raw)}
                if sorted(fields) != r["fields"]:p.error("template fields disagree")
                data = TOKEN.sub(lambda m: os.fsencode(params[m[1].decode()]), raw)
                f = base / rel
                f.parent.mkdir(parents=True, exist_ok=True)
                mode = r["mode"]
                if not isinstance(mode,int) or mode & ~0o777:p.error("invalid file mode")
                if r["kind"] == "symlink":
                    target = os.fsdecode(data)
                    safe_name(target)
                    links.append((f,target,mode))
                elif r["kind"] == "file":
                    with f.open("xb") as out:out.write(data)
                    f.chmod(mode)
                else:p.error("unknown entry kind")
            for f,target,mode in links:
                f.symlink_to(target)
                if stat.S_IMODE(f.lstat().st_mode) != mode:
                    os.chmod(f,mode,follow_symlinks=False)
            # The manifest has one top-level historical build directory. Claim the
            # new destination with mkdir before the single atomic directory move.
            if {q.parts[0] for q in all_paths} != {"build"}:
                p.error("expected one build/ tree")
            destination.mkdir(mode=0o700)
            try:
                (base / "build").rename(destination / "build")
            except BaseException:
                if not any(destination.iterdir()):
                    destination.rmdir()
                raise
        finally:
            shutil.rmtree(base)
    print(f"Restored {len(rows)} selected files and links.")


if __name__ == "__main__":
    main()
