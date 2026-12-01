"""Restore selected historical staging files from the formal BAR.app bundled assets."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile


def digest(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def safe(base, name):
    rel = Path(name)
    if rel.is_absolute() or '..' in rel.parts:
        raise ValueError('Invalid relative path')
    file = base / rel
    if not file.parent.resolve().is_relative_to(base):
        raise ValueError('Invalid parent directory')
    return file


def restore(data, app, project):
    assets = (app / 'Contents/Resources/bundled-assets').resolve(strict=True)
    project = project.resolve(strict=True)
    count = 0
    for row in data['entries']:
        source = safe(assets, row['path'])
        destination = safe(project, str(Path(data['roots'][row['stage']]) / row['path']))
        destination.parent.mkdir(parents=True, exist_ok=True)
        if row['kind'] == 'file':
            if source.is_symlink() or digest(source) != row['sha256']:
                raise ValueError('Formal input mismatch: ' + row['path'])
            if destination.is_symlink():
                raise FileExistsError(destination)
            if destination.exists():
                if not destination.is_file() or digest(destination) != row['sha256'] or (destination.stat().st_mode & 0o7777) != row['mode']:
                    raise FileExistsError(destination)
            else:
                with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as stream:
                    temp = Path(stream.name)
                try:
                    shutil.copyfile(source, temp)
                    os.chmod(temp, row['mode'])
                    os.utime(temp, ns=(row['mtimeNs'],row['mtimeNs']))
                    os.link(temp, destination)
                finally:
                    temp.unlink(missing_ok=True)
        else:
            if not source.is_symlink() or os.readlink(source) != row['target']:
                raise ValueError('Formal link mismatch: ' + row['path'])
            if not destination.is_symlink():
                destination.symlink_to(row['target'])
            elif os.readlink(destination) != row['target']:
                raise FileExistsError(destination)
        count += 1
    return count


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--app', type=Path, required=True)
    parser.add_argument('--project', type=Path, required=True)
    args = parser.parse_args()
    manifest = json.loads(Path(__file__).with_name('manifest.json').read_bytes())
    print('Restored or verified entries:', restore(manifest, args.app, args.project))
