"""Restore a public portable or a byte-exact historical native build selection."""
import argparse
from contextlib import contextmanager
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import secrets
import stat
import struct
import zlib

MANIFEST = '15520b088730a5ef2f5c3811012849093ad3f275154b3c30939fbfef86bea09c'
DIR = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW

def sha(b):return hashlib.sha256(b).hexdigest()

def file_hash(f):
    h=hashlib.sha256()
    for part in iter(lambda:f.read(1024*1024),b''):h.update(part)
    return h.hexdigest()

@contextmanager
def parent_fd(root,p,create):
    fd=os.open(root,DIR)
    try:
        for part in p.parent.parts:
            if create:
                try:os.mkdir(part,0o755,dir_fd=fd)
                except FileExistsError:pass
            opened=os.open(part,DIR,dir_fd=fd);os.close(fd);fd=opened
        yield fd
    finally:os.close(fd)

def existing(fd,name,expected,mode):
    try:s=os.stat(name,dir_fd=fd,follow_symlinks=False)
    except FileNotFoundError:return False
    if not stat.S_ISREG(s.st_mode) or stat.S_IMODE(s.st_mode)!=mode:raise ValueError('Existing destination has a different type or mode: '+name)
    handle=os.open(name,os.O_RDONLY|os.O_NOFOLLOW,dir_fd=fd)
    with os.fdopen(handle,'rb') as f:
        if file_hash(f)!=expected:raise ValueError('Existing content differs: '+name)
    return True

def fields(data):
    assert data[:4]==bytes.fromhex('cffaedfe')
    k=32;cs=uuid=None
    for _ in range(struct.unpack_from('<I',data,16)[0]):
        c,n=struct.unpack_from('<II',data,k)
        if c==0x1b:uuid=k+8
        if c==0x1d:cs=struct.unpack_from('<II',data,k+8)[0]
        k+=n
    assert uuid and cs
    magic,_,cnt=struct.unpack_from('>III',data,cs);assert magic==0xfade0cc0 and cnt==1
    kind,cd=struct.unpack_from('>II',data,cs+12);cd+=cs;assert kind==0 and struct.unpack_from('>I',data,cd)[0]==0xfade0c02
    h_off,_,_,count,limit=struct.unpack_from('>IIIII',data,cd+16);size,ht,_,ps=data[cd+36:cd+40]
    assert ht==2 and size==32 and ps==12 and count==(limit+4095)//4096
    return uuid,cd+h_off,count,limit

def repair(data,uuid):
    off,h,count,limit=fields(data);out=bytearray(data);out[off:off+16]=bytes.fromhex(uuid)
    for i in range(count):
        out[h+i*32:h+(i+1)*32]=hashlib.sha256(out[i*4096:min(limit,(i+1)*4096)]).digest()
    return bytes(out)

class Bundle:
    def __init__(self,directory):
        self.directory=directory;compressed=(directory/'native-manifest.json.gz').read_bytes()
        if sha(compressed)!=MANIFEST:raise ValueError('Manifest digest mismatch')
        self.manifest=json.loads(gzip.decompress(compressed))
        if self.manifest['formatVersion']!=2:raise ValueError('Unsupported format')
        for name,row in self.manifest['packs'].items():
            with (directory/name).open('rb') as f:
                if file_hash(f)!=row['sha256'] or f.tell()!=row['bytes']:raise ValueError('Pack digest mismatch: '+name)
        self.handles={}
    def read(self,key):
        name,off,packed,size=self.manifest['objects'][key]
        if name not in self.handles:self.handles[name]=(self.directory/name).open('rb')
        f=self.handles[name];f.seek(off);b=zlib.decompress(f.read(packed))
        if len(b)!=size or sha(b)!=key:raise ValueError('Object validation failed')
        return b
    def close(self):
        for f in self.handles.values():f.close()
    def stored(self,record):
        raw=b''.join(self.read(key) for key in record['chunks'])
        parts=[];prev=0
        for off,(kind,name,enc) in record['systemAnchors']:
            if off<prev or raw[off:off+1]!=bytes([1]):raise ValueError('Invalid filesystem-anchor record')
            parts.append(raw[prev:off])
            if kind=='posix-dir':value=os.path.join(os.path.sep,name).encode(enc)
            elif kind=='filesystem-root':value=os.path.sep.encode(enc)
            elif kind=='windows-drive':value=(name+':'+(chr(92) if enc=='backslash' else os.path.sep)).encode()
            else:raise ValueError('Unknown platform path anchor')
            parts.append(value);prev=off+1
        parts.append(raw[prev:]);value=b''.join(parts)
        if len(value)!=record['bytes']:raise ValueError('Stored byte count mismatch')
        return value
    def content(self,row,ctx,portable):
        base=self.stored(row['base'])
        out=[];prev=0
        for pos,k,e in row['insertions']:
            if pos<prev or pos>len(base):raise ValueError('Invalid insertion position')
            if k not in ctx:raise ValueError('Missing original path input: '+k)
            out.extend([base[prev:pos],ctx[k].encode(self.manifest['encodingOrder'][e])]);prev=pos
        out.append(base[prev:]);data=b''.join(out)
        if portable:
            n=row['portableBytes'];data=bytearray(data[:n])+bytes(max(0,n-len(data)))
            for off,chunk in row['portablePages']:
                part=self.stored(chunk)
                if off+len(part)>n:raise ValueError('Invalid replacement page')
                data[off:off+len(part)]=part
            want=row['portableSHA256']
        else:
            n=row['originalBytes']
            if row['originalDigestInPrivateContext']:
                item=ctx.get('_originalFiles',{}).get(row['path'])
                if not item:raise ValueError('Exact reconstruction requires the private verification profile for '+row['path'])
                if row['recomputeOriginalCodeDirectory']:data=repair(data,item['originalUUID'])
                want=item['sha256']
            else:want=row['originalSHA256']
        if len(data)!=n or sha(data)!=want:raise ValueError('Reconstructed bytes differ for '+row['path']+'; check the original local path context')
        return data,want

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--destination',type=Path,required=True,help='New archive copy, or an existing directory with matching files')
    p.add_argument('--mode',choices=('portable','exact'),default='portable')
    p.add_argument('--context',type=Path,help='Private local JSON carrying the original path strings for exact recovery')
    p.add_argument('--only',action='append',default=[],help='Restore a matching archive path or directory, repeatable')
    p.add_argument('--check-only',action='store_true',help='Decode and verify selected bytes without writing them')
    p.add_argument('--original-checkout',type=Path,help='Historical checkout path override for exact recovery')
    p.add_argument('--original-home',type=Path,help='Historical home path override for exact recovery')
    a=p.parse_args()
    if a.context and a.mode!='exact':p.error('--context is used only for exact recovery')
    b=Bundle(Path(__file__).resolve().parent)
    try:
        portable=a.mode=='portable'
        ctx={k:v['spelling'] for k,v in b.manifest['portableDefaults'].items()} if portable else (json.loads(a.context.read_bytes()) if a.context else {})
        if not portable and '_bindings' in ctx:
            link=ctx['_bindings']
            ctx.update(home=str(a.original_home or Path.home()),checkout=str(a.original_checkout or Path.cwd()))
            ctx['mac_temp']=os.path.join(os.path.sep,'var','folders',link['mac_temp']['historicRelative'])
            ctx['gcc_temp']=os.path.join(os.path.sep,'private','tmp',link['gcc_temp']['historicRelative'])
        selected=[row for row in b.manifest['files'] if not a.only or any(row['path']==q.rstrip('/') or row['path'].startswith(q.rstrip('/')+'/') for q in a.only)]
        if not selected:raise ValueError('No matching archive paths')
        if a.destination.is_symlink():raise ValueError('Destination root is a symlink')
        # Preflight every byte and existing path before creating any restored file.
        reused=created=0
        for row in selected:
            path=PurePosixPath(row['path'])
            if path.is_absolute() or '..' in path.parts or path.parts[0]!='build':raise ValueError('Invalid archive path')
            data,want=b.content(row,ctx,portable)
            if a.destination.exists():
                try:
                    with parent_fd(a.destination,path,False) as fd:existing(fd,path.name,want,row['mode'])
                except FileNotFoundError:pass
        if not a.check_only:
            a.destination.mkdir(parents=True,exist_ok=True)
            for row in selected:
                path=PurePosixPath(row['path']);data,want=b.content(row,ctx,portable)
                with parent_fd(a.destination,path,True) as fd:
                    if existing(fd,path.name,want,row['mode']):reused+=1;continue
                    tmp='.native-restore-'+secrets.token_hex(12)
                    h=os.open(tmp,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600,dir_fd=fd)
                    try:
                        with os.fdopen(h,'wb') as f:f.write(data);os.fchmod(f.fileno(),row['mode'])
                        try:os.link(tmp,path.name,src_dir_fd=fd,dst_dir_fd=fd,follow_symlinks=False);created+=1
                        except FileExistsError:
                            if not existing(fd,path.name,want,row['mode']):raise
                            reused+=1
                    finally:os.unlink(tmp,dir_fd=fd)
        print(json.dumps({'mode':a.mode,'checked':len(selected),'created':created,'reused':reused}))
    finally:b.close()
if __name__=='__main__':main()
