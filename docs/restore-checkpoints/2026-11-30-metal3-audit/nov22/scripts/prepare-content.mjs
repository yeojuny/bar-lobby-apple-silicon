import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
import { createRequire } from 'node:module';

const root = process.cwd();
const output = import.meta.dirname;
const require = createRequire(import.meta.url);
const gate = require(path.join(root, 'tools/lib/run94-current-content-gate.cjs'));
const assetRoots = ['BAR','BAR-Run91','BAR-Metal4'].map(name =>
  path.join(os.homedir(), 'Library/Application Support', name, 'assets'));
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const md5 = bytes => crypto.createHash('md5').update(bytes).digest('hex');
const files = new Map(), tags = [], selectedSdps = {};
const upstream = 'rapid/repos-cdn.beyondallreason.dev/';
const gameLine = 'byar:test,5f5916abbedbb6a873e1d6ab4c78fe02,,Beyond All Reason test-31671-ad2e1b7';
const menuName = 'BYAR Chobby test-4660-15c02d2';
const menuLine = `byar-chobby:test,bee54bdf0301b8043cf585c53f57cf68,rapid://chobby:test,${menuName}`;
let alias;
function add(relative, file, bytes = fs.readFileSync(file)) {
  if (!files.has(relative)) files.set(relative, { relative, path:file, bytes:bytes.length, sha256:sha(bytes) });
}
function readExisting(relative, check = () => true) {
  for (const dir of assetRoots) {
    const name = path.join(dir,relative);
    if (!fs.existsSync(name) || !fs.lstatSync(name).isFile()) continue;
    const bytes = fs.readFileSync(name);
    if (check(bytes)) return [name,bytes];
  }
  throw Error('Missing verified content: '+relative);
}
fs.mkdirSync(path.join(output,'content-index'));
for (const [kind, repo, line] of [['game','byar',gameLine],['menu','byar-chobby',menuLine]]) {
  const relative = upstream+repo+'/versions.gz';
  const [, versions] = readExisting(relative);
  const rows = zlib.gunzipSync(versions).toString('utf8').trim().split('\n');
  const signature = line.split(',').slice(1,2)[0];
  const original = rows.find(row => row.split(',')[1]===signature && row.split(',').at(-1)===line.split(',').at(-1));
  if (!original) throw Error('Pinned version row absent: '+kind);
  const tag = repo+':test';
  const stagedLine = tag+','+original.split(',').slice(1).join(',');
  const index = path.join(output,'content-index',repo+'.gz');
  const content = zlib.gzipSync(rows.filter(row => !row.startsWith(tag+',')).concat(stagedLine).join('\n')+'\n');
  fs.writeFileSync(index,content,{flag:'wx'});
  add(relative,index,content);
  tags.push({relative,tag,line:stagedLine});
  const sdp = 'packages/'+signature+'.sdp';
  selectedSdps[kind] = sdp;
  const [file, bytes] = readExisting(sdp);
  add(sdp,file,bytes);
  for (const entry of gate.parseSdpIndex(zlib.gunzipSync(bytes))) {
    const relative = 'pool/'+entry.md5.slice(0,2)+'/'+entry.md5.slice(2)+'.gz';
    const isAlias = kind==='menu' && entry.name==='luamenu/addons/engineversion.lua';
    if (files.has(relative) && !isAlias) continue;
    let found;
    const valid = packed => {
      const raw = zlib.gunzipSync(packed,{maxOutputLength:entry.size+1});
      return raw.length===entry.size && zlib.crc32(raw)===entry.crc32 && md5(raw)===entry.md5;
    };
    try { found = readExisting(relative, packed => {try{return valid(packed);}catch{return false;}}); }
    catch(e) {
      // The live launcher can replace exactly the menu engine-version member.
      if (!isAlias) throw e;
      const res = await fetch('https://repos-cdn.beyondallreason.dev/byar-chobby/'+relative,{signal:AbortSignal.timeout(15000)});
      if (!res.ok) throw e;
      const packed = Buffer.from(await res.arrayBuffer());
      if (!valid(packed)) throw Error('Official menu member integrity mismatch');
      const saved = path.join(output,'content-index','official-menu-member.gz');
      fs.writeFileSync(saved,packed,{flag:'wx'});
      found = [saved,packed];
    }
    add(relative,...found);
    if (isAlias) alias = {relative,officialRawSha256:sha(zlib.gunzipSync(found[1]))};
  }
}
for (const name of ['maps/seths_ravine_remake_1.3.1.sd7','maps/seths_ravine_remake_1.3.1.sd7.md5.gz','rapid/repos.gz']) {
  try { add(name,...readExisting(name)); }
  catch(e) { if (name !== 'rapid/repos.gz') throw e; }
}
const app = path.join(root,'artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app');
const asar = fs.readFileSync(path.join(app,'Contents/Resources/app.asar'));
const headerBytes = asar.readUInt32LE(4);
const header = JSON.parse(asar.subarray(16,16+asar.readUInt32LE(12)));
const entries = ['.vite/build/main.cjs','.vite/build/main.js'].map(name => name.split('/').reduce((m,n)=>m?.files?.[n],header));
const main = entries.find(entry => entry?.offset !== undefined);
if (!main || !alias) throw Error('Missing reviewed alias or launcher writer');
const start = 8+headerBytes+Number(main.offset);
alias.engineVersion = '2026.09.01-24-g01efdf4 master';
alias.writer = {appAsarSha256:sha(asar),mainSha256:sha(asar.subarray(start,start+main.size))};
const sources = [...files.values()].sort((a,b)=>a.relative.localeCompare(b.relative));
const baseBytes = sources.reduce((sum,row)=>sum+row.bytes,0);
const expected = {files:sources,tags,selectedSdps,menuAlias:alias,baseFiles:sources.length,baseBytes,
  maxBytes:baseBytes+8*1024*1024,maxFiles:sources.length+128,menuName};
fs.writeFileSync(path.join(output,'content-files.json'),JSON.stringify(expected,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({files:sources.length,baseBytes,selectedSdps,menuName}));
