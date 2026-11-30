from pathlib import Path
import importlib.util
import json
import shutil

area = Path(__file__).resolve().parent
root = area.parents[2]
base = root/'artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app'
scratch = area/'mesa-diagnostic'
build = scratch/'build'
app = scratch/'BAR.app'


def module(name, file):
    spec = importlib.util.spec_from_file_location(name, root/'tools'/file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


pack = module('bar_pack', 'package-metal4-bar-candidate.py')
closure = module('bar_closure', 'run95-package-stack.py')
run, sha, inventory = pack.run, pack.sha, pack.inventory
run('/usr/bin/codesign','--verify','--deep','--strict',str(base))
before = inventory(base)
run('/bin/cp','-cR',str(base),str(app))
assert inventory(app)==before
mesa = 'Contents/Resources/bundled-assets/runtime/mesa-zink/lib/'
inputs = {mesa+path.name:path for path in (
    build/'src/egl/libEGL.1.dylib',
    build/'src/gallium/targets/dri/libgallium-26.3.0-devel.dylib',
)}
rows = []
for relative, raw in inputs.items():
    old, target = base/relative, app/relative
    old_loads = closure.loads(old)
    shutil.copy2(raw,target)
    args = ['/usr/bin/install_name_tool','-id',closure.dylib_id(old)]
    raw_loads = closure.loads(target)
    assert len(raw_loads)==len(old_loads)
    for dep in raw_loads:
        if dep not in old_loads:
            candidates = [p for p in old_loads if Path(p).name==Path(dep).name]
            assert len(candidates)==1 and not dep.startswith(('/System/Library/','/usr/lib/'))
            args.extend(['-change',dep,candidates[0]])
    new_rpaths = closure.rpaths(target)
    for rp in new_rpaths:
        if rp not in closure.rpaths(old):
            args.extend(['-delete_rpath',rp])
    for rp in closure.rpaths(old):
        if rp not in new_rpaths:
            args.extend(['-add_rpath',rp])
    run(*args,str(target))
    assert closure.loads(target)==old_loads and set(closure.rpaths(target))==set(closure.rpaths(old))
    run('/usr/bin/codesign','--force','--sign','-',str(target))
    assert pack.text_sha(raw)==pack.text_sha(target)
    rows.append({'path':str(target),'rawSha256':sha(raw),'packagedSha256':sha(target)})

run('/usr/bin/codesign','--force','--sign','-',
    '--preserve-metadata=identifier,entitlements,requirements,flags,runtime',str(app))
run('/usr/bin/codesign','--verify','--deep','--strict',str(app))
after = inventory(app)
assert set(after)==set(before) and inventory(base)==before
changes = [name for name in before if before[name]!=after[name]]
assert set(changes)<=set(inputs)|{'Contents/MacOS/BAR','Contents/_CodeSignature/CodeResources'}
assert closure.signature_prefix(app/'Contents/MacOS/BAR')==closure.signature_prefix(base/'Contents/MacOS/BAR')
audit = {'app':str(app),'parent':str(base),'changedEntries':changes,'libraries':rows,
         'parentInventoryPreserved':True,'strictSignatureVerified':True,'executablePrefixPreserved':True}
with (scratch/'package.json').open('x') as f:
    json.dump(audit,f,indent=2)
print(json.dumps(audit))
