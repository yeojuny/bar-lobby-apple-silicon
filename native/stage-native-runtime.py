"""Stage the verified shared dependencies alongside a restored historical archive."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile

PIN='ba96fd043197df4ba27159e015c16b4deac210bfe10e81cbdcf97df74dd78176'

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--destination',type=Path,required=True,help='Restored archive root with the build directory')
    p.add_argument('--app',type=Path,required=True,help='Matching formal v1.0.3 BAR.app')
    p.add_argument('--mode',choices=('portable','exact'),default='portable')
    p.add_argument('--context',type=Path,help='Private original verification profile for exact-mode inputs')
    a=p.parse_args()
    context=json.loads(a.context.read_bytes()) if a.context else {}
    meta=Path(__file__).with_name('native-runtime.json')
    if digest(meta)!=PIN:p.error('Unexpected runtime manifest')
    info=json.loads(meta.read_bytes());root=a.destination.resolve();assets=(a.app/'Contents/Resources/bundled-assets').resolve()
    if not assets.is_dir():p.error('Formal 1.0.3 bundle not found')
    sources={};rows=[]
    for group,entries in info['groups'].items():
        for name,ref in entries.items():
            base=assets if ref.startswith('app:') else root
            rel=ref.split(':',1)[1];entry=info['sources'][ref];h=entry['sha256'] if ref.startswith('app:') else (entry.get(a.mode+'SHA256') or context.get('_originalFiles',{}).get(rel,{}).get('sha256'))
            if not h:p.error('Exact-mode runtime input requires the private verification profile: '+rel)
            path=base/rel
            if not path.is_file() or not path.resolve().is_relative_to(base):p.error('Missing in-scope runtime input: '+rel)
            sources[h]=path;rows.append((group,name,h))
    for h,path in sources.items():
        if digest(path)!=h:p.error('Input hash mismatch: '+path.name)
    dst=root/'.bar-native'
    if dst.is_symlink():p.error('Runtime destination is a symlink')
    if dst.exists():
        for g,n,h in rows:
            target=dst/g/n
            if target.is_symlink() or not target.is_file() or digest(target)!=h:p.error('Existing runtime differs: '+n)
        for g in info['groups']:
            if json.loads((dst/g/'MoltenVK_icd.json').read_bytes())!=info['icd']:p.error('Existing ICD configuration differs')
        print(f'Verified {len(rows)} runtime names from {len(sources)} distinct files')
        return
    with tempfile.TemporaryDirectory(prefix='.native-stage-',dir=root) as tmp:
        work=Path(tmp)/'ready';store=work/'_store';store.mkdir(parents=True)
        for h,src in sources.items():
            dstfile=store/h;shutil.copyfile(src,dstfile);dstfile.chmod(0o755)
            if digest(dstfile)!=h:raise RuntimeError('Staged runtime copy differs')
        for group in info['groups']:
            (work/group).mkdir()
            (work/group/'MoltenVK_icd.json').write_text(json.dumps(info['icd'],indent=2)+'\n')
        for group,name,h in rows:os.link(store/h,work/group/name)
        work.rename(dst)
    print(f'Staged {len(rows)} runtime names from {len(sources)} distinct files')
if __name__=='__main__':main()
