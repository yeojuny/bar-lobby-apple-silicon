#!/usr/bin/env python3
"""Restore a historical source tree using the preserved v1.0.3 wrapper + deltas.

Usage: python3 restore-engines.py --wrapper BAR-1.0.3-sources.tar.gz --list
       python3 restore-engines.py --wrapper ... --archive <old basename> --output NEW_DIRECTORY
Keep engine-source-catalog.json.gz and engine-source-deltas.zip beside this script.
"""
import argparse, gzip, hashlib, io, json, os, tarfile, zipfile
from pathlib import Path, PurePosixPath

def digest(b):return hashlib.sha256(b).hexdigest()
def safe(p):
    q=PurePosixPath(p)
    if q.is_absolute() or '..' in q.parts:raise ValueError('Unsafe member '+p)
    return p

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--wrapper',type=Path,required=True);p.add_argument('--list',action='store_true');p.add_argument('--archive');p.add_argument('--output',type=Path);a=p.parse_args()
    here=Path(__file__).resolve().parent;catalog=json.loads(gzip.decompress((here/'engine-source-catalog.json.gz').read_bytes()))
    if a.list:
        for r in catalog['sourceTrees']:print(Path(r['path']).name)
        return
    choices=[r for r in catalog['sourceTrees'] if r['path']==a.archive or Path(r['path']).name==a.archive]
    if len(choices)!=1 or not a.output:p.error('Choose one listed archive and a new output directory')
    row=choices[0];assert not a.output.exists(),'Output must not exist'
    assert digest(a.wrapper.read_bytes())==catalog['wrapperSHA256']
    component=catalog['canonical'][row['lane']]
    with tarfile.open(a.wrapper,'r:gz') as t:b=t.extractfile(component['member']).read()
    assert digest(b)==component['sha256'];base=catalog['canonicalTrees'][row['lane']]
    current={k:v for k,v in base.items() if k not in row['deleted']};current.update(row['changes'])
    assert digest(json.dumps(current,sort_keys=True,separators=(',',':')).encode())==row['treeSHA256']
    pack=here/catalog['pack'];assert digest(pack.read_bytes())==catalog['packSHA256'];a.output.mkdir(parents=True)
    regular={};special=[]
    with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t,zipfile.ZipFile(pack) as z:
        members={'/'.join(PurePosixPath(m.name).parts[1:]):m for m in t if len(PurePosixPath(m.name).parts)>1}
        for rel,r in sorted(current.items()):
            dest=a.output/safe(rel);dest.parent.mkdir(parents=True,exist_ok=True)
            if r['type']=='5':dest.mkdir(exist_ok=True);continue
            if r['type'] not in ('0','\x00'):special.append((rel,r));continue
            if base.get(rel,{}).get('sha256')==r['sha256']:data=t.extractfile(members[rel]).read()
            else:data=z.read('objects/'+r['sha256'])
            assert len(data)==r['bytes'] and digest(data)==r['sha256'];dest.write_bytes(data);dest.chmod(r['mode']);regular[rel]=r
    # Links are created last, preventing archive links from redirecting writes.
    for rel,r in special:
        dest=a.output/safe(rel)
        if r['type']=='2':os.symlink(r['link'],dest)
        elif r['type']=='1':
            target=r['link'];prefix=row['root']+'/'
            if target.startswith(prefix):target=target[len(prefix):]
            os.link(a.output/safe(target),dest)
        else:raise ValueError('Unsupported archive entry '+r['type'])
    for rel,r in sorted(current.items(),reverse=True):
        dest=a.output/rel
        if r['type']=='5':dest.chmod(r['mode'])
        elif r['type']=='2':assert os.readlink(dest)==r['link']
        elif r['type'] in ('0','\x00'):assert digest(dest.read_bytes())==r['sha256'] and dest.stat().st_mode&0o7777==r['mode']
    print(json.dumps({'archive':row['path'],'entries':len(current),'sourceTreeVerified':True,'output':str(a.output)}))

if __name__=='__main__':main()
