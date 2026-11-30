from pathlib import Path
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import threading
import time

base = Path(__file__).resolve().parent
root = base.parents[2]
recovery = base / 'recovery'
parent = root / 'artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app'
app = base/'mesa-diagnostic/BAR.app'
version = '2026.09.01-24-g01efdf4 master'
pinned_assets = root / 'artifacts/validation/small-indirect-batch-20261025/performance-retry1/inputs'
node = '/opt/homebrew/bin/node'


def load_helper(name, filename):
    spec = importlib.util.spec_from_file_location(name, recovery / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pin(file):
    with Path(file).open('rb') as stream:
        return {'path': str(file), 'sha256': hashlib.file_digest(stream, 'sha256').hexdigest()}


def write_json(file, data):
    with file.open('x') as stream:
        json.dump(data, stream, indent=2)
        stream.write('\n')


assert sys.argv[1:] == ['diagnostic-metal3']
arm = base / sys.argv[1]
arm.mkdir()
screen = load_helper('screen', 'screen-guard-locked-allowed.py')
idle = load_helper('idle', 'idle-input-guard.py')
runtime = app / 'Contents/Resources/bundled-assets/runtime'
app_asar = app / 'Contents/Resources/app.asar'
components = root / 'artifacts/validation/metal3-metal4-advice-review-20261106/actual-app-components.json'
components_record = json.loads(components.read_bytes())['small']
for file, value in components_record['files'].items():
    assert pin(parent / file)['sha256'] == value['sha256'], file
inventory = subprocess.check_output([node, str(recovery/'inventory-digest.mjs'), str(app)], text=True).strip()
manifest = base / 'content-files-v2.json'
preflight = recovery / 'sdl-hidden-preflight.json'
sdl = pin(runtime / 'sdl3/lib/libSDL3.0.dylib')
guard = pin(recovery / 'libhidden-fullscreen.dylib')
shared = [sdl] + [pin(runtime / relative) for relative in (
    'mesa-zink/lib/libEGL.1.dylib',
    'mesa-zink/lib/libgallium-26.3.0-devel.dylib',
    'moltenvk-pr2746/lib/libMoltenVK.1.4.3.dylib',
    'moltenvk-pr2746/MoltenVK_icd.json',
    'vulkan-loader/lib/libvulkan.1.4.365.dylib',
)]
auth = arm / 'authorization.json'
write_json(auth, {'humanRequest':'Historical authorized benchmark description (archival copy)',
                  'arm':'diagnostic', 'maximumGameSessions':1})
schema = 'metal3-clear20-diagnostic-v1'
plan = {
    'schema':schema, 'authorization':pin(auth), 'sourceAudit':pin(base/'mesa-diagnostic/package.json'),
    'benchmarkRole':'parent', 'app':{'app':str(app),'inventorySha256':inventory},
    'appAsar':pin(app_asar),'protectedApps':[{'app':str(parent),'inventorySha256':subprocess.check_output([node,str(recovery/'inventory-digest.mjs'),str(parent)],text=True).strip()}],'sequence':['lobby:single'],
    'lanes':{'lobby':{'engine':{'version':version, **pin(app/'Contents/Resources/bundled-assets/engine'/version/'spring')},
                     'guard':guard}},
    'hiddenQualification':{'preflight':pin(preflight),'sdlSha256':sdl['sha256'],'guardSha256':guard['sha256']},
    'sdlSha256':sdl['sha256'],'sharedRuntime':shared,
    'scene':pin(recovery/'scene.txt'),'controller':pin(base/'mesa-diagnostic/controller.lua'),
    'qualifiedAdapters':{'lobby':pin(recovery/'benchmark-bootstrap.cjs')},
    'acceptanceBootstrap':pin(recovery/'metal-bootstrap.cjs'),
    'contentFiles':pin(manifest),
    'inputPins':{str(f.relative_to(pinned_assets)):pin(f) for f in (
        pinned_assets/'state/config/settings.json', pinned_assets/'state/data/springsettings.cfg',
        pinned_assets/'state/data/LuaUI/Config/BYAR.lua')},
    'game':'Beyond All Reason test-31671-ad2e1b7','menu':json.loads(manifest.read_bytes())['menuName'],
    'map':'Seths Ravine Remake 1.3.1','mesaGitSha1':'45019c28811991cc02f87f0360235b8e4c369155',
    'mvkGitRev':'f52facf7','nativeMetal4':False,'disableAsyncWait':True,
    'power':{'source':'AC Power','lowPowerMode':False},'screenStopPath':str(arm/'screen-stop.json'),
    'benchmark':{'command':'luarules benchmark armbull armbull 80 8 1400','wallSeconds':20,'warmupSeconds':5},
    'expectedDrawable':{'width':1512,'height':950},
}
host_file = arm/'effective-host.mjs'
old = str(root/'artifacts/validation/small-indirect-batch-20261025/performance-retry1')
host = (recovery/'effective-host.mjs').read_text()
host = host.replace(old+'/1-Small-metal4',str(arm)).replace(old,str(recovery))
host = host.replace('indirect20-1-Small-v1-retry1',schema)
# These libraries are mapped with their canonical full version names.
with host_file.open('x') as f:
    f.write(host)
subprocess.run([node,'--check',str(host_file)],check=True)
plan['executionFiles'] = [pin(f) for f in (host_file,Path(__file__),recovery/'idle-input-guard.py',
                          recovery/'screen-guard-locked-allowed.py')]
write_json(arm/'plan.json',plan)
assert screen.power() == {'lowPower':False,'thermal':0}
assert "'AC Power'" in subprocess.check_output(['/usr/bin/pmset','-g','batt'],text=True)
stop = threading.Event()
failures = []
error = None
outcome = {'status':'stopped','newGameLimit':1,'automaticRetry':False}


def observe():
    row = idle.sample()
    idle.record(arm/'idle-load-observations.jsonl', row)
    info = screen.check()
    info['atUnix'] = time.time()
    idle.record(arm/'screen-observations.jsonl', info)
    if info['power'] != {'lowPower':False,'thermal':0}:
        raise RuntimeError('Power mode or thermal condition changed')
    return row


def monitor():
    while not stop.wait(2):
        try:
            observe()
        except Exception as e:
            failures.append(str(e))
            write_json(arm/'screen-stop.json',{'error':str(e)})
            stop.set()


try:
    with screen.guard(arm/'screen-guard.json'):
        observe()
        thread = threading.Thread(target=monitor,daemon=True)
        thread.start()
        try:
            expiry = time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime(time.time()+1800))
            grant = arm/'grant.json'
            write_json(grant,{'schema':schema+'-grant','authorized':True,'authorizationSource':pin(auth),
                             'planSha256':pin(arm/'plan.json')['sha256'],'strictHiddenOnly':True,
                             'visibleFallbackAllowed':False,'maximumGameSessions':1,'lane':'lobby',
                             'cacheMode':'single','sessionOrdinal':1,'expiresAt':expiry})
            env = {key:value for key,value in os.environ.items()
                   if not (key.startswith(('MVK_CONFIG_','MESA_','DYLD_','ZINK_','MTL_'))
                           or key in ('mesa_glthread','GALLIUM_THREAD','BAR_ZINK_MVK_DISABLE_ASYNC_WAIT'))}
            with (arm/'host.log').open('x') as log:
                ret = subprocess.run([node,'--input-type=module','-',str(arm/'plan.json'),str(grant)],
                                     input=host_file.read_bytes(),stdout=log,stderr=subprocess.STDOUT,
                                     cwd=root,env=env,check=False)
            observe()
            receipts = list((arm/'sessions').glob('*/execution-receipt.json'))
            if receipts:
                outcome['receipt'] = str(receipts[0])
            if ret.returncode or len(receipts)!=1 or failures:
                raise RuntimeError(f'Scoped host exited {ret.returncode} with {len(receipts)} receipt(s), monitor: {failures}')
            result = json.loads(receipts[0].read_bytes())
            assert result['status']=='completed-not-promoted' and result['protectedInputsUnchanged']
            assert result['gracefulQuit'] and not result['remainingOwnedProcesses']
            write_json(arm/'input-window.json',idle.assert_input_idle_window(arm,receipts[0]))
            outcome['status'] = 'completed'
        finally:
            stop.set()
            thread.join(timeout=10)
except (Exception,KeyboardInterrupt) as e:
    error = repr(e)
finally:
    outcome['error'] = error
    write_json(arm/'outcome.json',outcome)
    print(json.dumps(outcome))
if error:
    sys.exit(1)
