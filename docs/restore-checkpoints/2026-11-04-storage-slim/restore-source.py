"""Read-only checkpoint reader; writes only an explicitly requested scratch output.

python restore-source.py --list
python restore-source.py --path <catalog-relative-path> --output /scratch/file

Download this helper and its sibling manifest/catalog/packs from the same commit,
or pass --base-url pointing at this checkpoint's raw.githubusercontent.com path.
Historical gzip text objects restore decoded source content, not old gzip bytes.
"""
import argparse,gzip,hashlib,io,json,tarfile,urllib.request,zipfile
from pathlib import Path

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--list',action='store_true');p.add_argument('--path');p.add_argument('--output');p.add_argument('--base-url');p.add_argument('--workspace',help='Restore substituted workspace prefixes to this location');a=p.parse_args()
 home=Path(__file__).resolve().parent
 def read(name):
  if a.base_url:
   with urllib.request.urlopen(a.base_url.rstrip('/')+'/'+name,timeout=90) as r:return r.read()
  return (home/name).read_bytes()
 catalog=json.loads(gzip.decompress(read('source-catalog.json.gz')))['files']
 if a.list:
  for r in catalog:print(r['path'])
  return
 assert a.path and a.output,'Choose exactly one source path and scratch output'
 row=next(r for r in catalog if r['path']==a.path);output=Path(a.output);assert not output.exists(),'Output exists'
 if 'storage' in row:
  spec=row['storage']
  with urllib.request.urlopen(spec['url'],timeout=120) as response:data=response.read()
  if spec['kind']=='member-of-published-source-wrapper':
   assert sha(data)==spec['outerSHA256']
   with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as t:
    matches=[m for m in t if m.isfile() and m.name.endswith('/'+spec['memberSuffix'])];assert len(matches)==1;data=t.extractfile(matches[0]).read()
  assert sha(data)==row['originalSHA256']
 else:
  manifest=json.loads(read('manifest.json'));pins={r['path']:r for r in manifest['files']};packs={};chunks=[]
  for c in row['chunks']:
   if c['pack'] not in packs:
    raw=read(c['pack']);assert sha(raw)==pins[c['pack']]['sha256'];packs[c['pack']]=zipfile.ZipFile(io.BytesIO(raw))
   b=packs[c['pack']].read(c['member']);assert sha(b)==c['sha256'];chunks.append(b)
  data=b''.join(chunks);assert sha(data)==row['storedSHA256']
  if row.get('workspaceRelocated') and a.workspace:
   for pos in reversed(row['workspaceOffsets']):
    assert data[pos:pos+10]==b'$WORKSPACE';data=data[:pos]+a.workspace.encode()+data[pos+10:]
 output.parent.mkdir(parents=True,exist_ok=True);output.write_bytes(data);output.chmod(row['mode'])
 print(json.dumps({'source':row['path'],'output':str(output),'bytes':len(data),'sha256':sha(data),'representation':row.get('representation','source-file')},indent=2))

if __name__=='__main__':main()
