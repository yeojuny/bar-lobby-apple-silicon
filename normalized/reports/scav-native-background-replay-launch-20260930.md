# Private native background replay launch, 2026-09-30

## Finding

**The current Chobby loopback helper cannot forward `--hidden --window` through its existing request/options contract.** Do not invent an `args`, `extraArgs`, `hidden`, or `window` property: these are not consumed. The exact private-copy change is to prepend the two separate engine arguments to the helper's existing child argument array.

This was a source-only audit. Only this report was written. No game, Electron app, Wine, GPU probe, debugger, test, keychain operation, engine build/replacement, runner edit, or product edit was performed. The parent's replay runner was not read.

## Actual active source and packaged mapping

The retained helper sources are under `sources/bar-lobby/src/main/game/`, not a top-level `src/main/chobby*` path:

- chobby-loopback-helper.ts:10 (project path `sources/bar-lobby/src/main/game/chobby-loopback-helper.ts:10`): helper switch and options environment variable.
- chobby-launcher-loopback.ts:119 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:119`): request parser.
- chobby-launcher-loopback.ts:611 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:611`): actual start handler.
- native-engine-runner.ts:455 (project path `sources/bar-lobby/src/main/config/native-engine-runner.ts:455`): engine resolver.

The actual BAR.app archive (project path `BAR.app/Contents/Resources/app.asar`) was inspected by bounded, read-only member access, without extracting the repository or archive. Its `package.json` names `.vite/build/main.cjs` as the entry point; that member is 2,564,860 bytes. Its decoded member lines 274, 276, 278 and 279 contain the corresponding request parser, launch handler, launch-argument resolver and helper setup. These are member line numbers, not lines in the binary ASAR container.

**Source drift matters:** the packaged `handleStartNewSpring` additionally invokes `__barManagedGuard(...).verifyChobbyStart(...)` before overlay preparation. That call is absent from the retained handler source above. The packaged argument construction nevertheless matches the retained source. Do not rebuild the older source wholesale or bypass this additional launch behavior.

## Exact property and argument contract

### Helper process

The supplied mode is:

```text
BAR.app/Contents/MacOS/BAR --bar-chobby-loopback-helper --use-mock-keychain
```

This is documentation, not an executed command. The parent's mock-keychain switch was not separately audited.

`BAR_CHOBBY_LOOPBACK_HELPER_OPTIONS` must decode to an object whose **every value is a string**. The parser returns only:

```json
{
  "engineVersion": "2026.07.04",
  "assetsPath": "<existing live content root>",
  "bundledAssetsPath": "<existing incident dependency-audit bundled-assets>",
  "writeDataPath": "<private replay write directory>",
  "platform": "darwin"
}
```

See helper parser:19 (project path `sources/bar-lobby/src/main/game/chobby-loopback-helper.ts:19`), confirmed in packaged member line 279. Unknown string-valued properties are discarded; a boolean or array-valued extra property fails the all-string check.

The helper disables its own hardware acceleration, sets macOS activation policy to `prohibited`, and hides its dock entry: helper setup:43 (project path `sources/bar-lobby/src/main/game/chobby-loopback-helper.ts:43`), also packaged line 279. **This applies to the Electron helper, not automatically to its native engine child.**

### Loopback request

The connection processes newline-delimited JSON and dispatches `name == "StartNewSpring"`: socket handling:313 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:313`).

```json
{
  "name": "StartNewSpring",
  "command": {
    "Engine": "recoil_2026.07.04",
    "StartDemoName": "<absolute private replay path>"
  }
}
```

Only these command fields survive parsing: `StartScriptContent`, `StartDemoName`, `Engine`, `SpringSettings`, each a nonempty string. Packaged member line 274 contains:

```js
function RU(e) {
  return Qu(e) ? {
    StartScriptContent: kn(e.StartScriptContent),
    StartDemoName: kn(e.StartDemoName),
    Engine: kn(e.Engine),
    SpringSettings: kn(e.SpringSettings)
  } : {};
}
```

Whitespace validation does not tokenize a field into multiple arguments. The engine name is normalized as a version/path component, not a shell command: normalizer:714 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:714`).

If supplied, `SpringSettings` is written to the private write directory, but the macOS handler **rewrites or inserts `Fullscreen = 1`**, including when the supplied text says zero: settings handling:679 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:679`), packaged lines 276-278. This is not a hidden-window option channel.

`StartScriptContent` takes precedence over `StartDemoName`; otherwise the demo name is returned unchanged as one launch argument: launch resolver:696 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:696`).

### Native spawn

The actual packaged line 276 constructs:

```js
r = await this.resolveStartNewSpringLaunchArg(t),
i = ["--write-dir", this.options.writeDataPath, "--isolation", r];
const o = _s.spawn(p.spawnCommand, i, {
  cwd: p.enginePath,
  detached: true,
  stdio: "ignore",
  env: s
});
```

Retained equivalents: argument array:647 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:647`) and spawn:670 (project path `sources/bar-lobby/src/main/game/chobby-launcher-loopback.ts:670`).

On macOS, the spawn command is `./spring`: native-engine-runner.ts:246 (project path `sources/bar-lobby/src/main/config/native-engine-runner.ts:246`). The packaged resolver in member line 11 searches `assetsPath/engine/<version>` before `bundledAssetsPath/engine/<version>`, choosing the first containing `spring`. There is no caller-provided spawn-command field.

Consequences:

- Adding flags to the Electron helper's command line does not add them to this child array.
- Appending flags inside `StartDemoName` does not create separate engine argv entries.
- `detached: true` is not a request for a hidden or unfocused native window.
- Changing `Engine` to contain flags is not argument forwarding.
- Supplying `SpringSettings` cannot be used here to request `Fullscreen = 0`.

## Minimal private-copy approach, not implemented

For the parent's private diagnostic launcher, retain a runnable **private helper/app copy of the current packaged code**, and change only the array inside that copy's `handleStartNewSpring`:

```js
// Current packaged statement:
i = ["--write-dir", this.options.writeDataPath, "--isolation", r];

// Private diagnostic-copy statement:
i = ["--hidden", "--window",
     "--write-dir", this.options.writeDataPath, "--isolation", r];
```

This is a private code change, **not an existing request property**. Scope any transformation to the identified handler and require exactly one intended match; do not globally rewrite every engine launch. Retain the current packaged guard, overlay preparation, environment construction, engine resolver, child tracking and helper-only activation policy.

Keep the parent's existing engine version, live content root, audited bundled-assets root, private write directory and replay request unchanged. The selected engine remains the unchanged native engine; do not replace it with a shell shim, modify a shared engine symlink target, rebuild it, or alter its bytes. A private copy need not duplicate or modify engine/content inputs just to add these argv tokens.

Do not edit the production `app.asar`, either retained helper source, or the parent's runner from this sidecar. Preparing a runnable private app/archive copy and any associated private packaging/signing is work for the parent, not a completed artifact of this audit. Merely editing TypeScript would not change the current packaged helper.

The desired resulting native argv is exactly:

```text
./spring --hidden --window --write-dir <private-write-dir> --isolation <absolute-replay>
```

## Hidden-run control and proof limits

The parent supplied the pinned engine's `--hidden` availability and SpringApp source reference. This audit establishes **how the actual helper does and does not deliver arguments**, not an independent engine-window implementation audit.

A private control widget must use simulation `GameFrame` for speed changes, target-frame handling and stop/quit control if hidden execution skips `Update`. Do not make successful termination depend solely on a render/update callback. The parent should keep its external timeout and bounded evidence handling as a fallback; no widget or runner was inspected or edited here.

No foreground-window or hidden-replay qualification occurred. The helper's nonactivating policy and the proposed engine argv do not by themselves prove that the native child will never affect macOS focus, avoid every transient window, or advance/stop correctly while hidden. `--hidden` is not a claim of headless operation or no GPU initialization. Those remain bounded execution checks owned by the parent.
