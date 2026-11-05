# 1.0.3+A startup panel initialization repair — 2026-10-23

The separate signed local app is `artifacts/runtime/startup-magenta-fix-20261023/BAR.app`. The primary Lobby path was recorded through loading into the actual official `Beyond All Reason test-31671-ad2e1b7` game on `Shore_to_Shore_V3`. Its first captured world frame already contains the normal build menu and Info panel, without the former magenta rectangles.

## Change and performance scope

The official widgets allocated their content texture while warming unit pictures, deferred drawing that texture, and nevertheless composited it. RAE's reviewed `startup-magenta/original-widget-delta.patch` supplied the narrow correction: record whether each content texture is new, and allow its first render before its first composite. The same correction is applied by two small immutable archive delegates, `gui_gridmenu.lua` and `gui_info.lua`, in both BAR lanes. The actual current source diff is in the evidence directory's `actual-widget-delta.patch`.

The ordinary warmup batch size, subsequent redraw conditions, caching, widget visuals and gameplay content remain unchanged. Each new content texture may receive one additional initial fill while warmup is pending. There is no additional content render per settled frame: the focused actual-source harness checks 120 settled frames, warmup progression and texture recreation for both widgets in both lanes. This supports a low expectation of sustained FPS cost; it is not a controlled FPS or startup latency benchmark. Initial rendering work can move earlier and can increase the work of that first draw.

Each delegate reads the official ZIP source, requires unique known anchors, compiles the complete widget in its original environment, and logs `first-cache=applied`. Already corrected source is kept, and an unsupported source layout is left unchanged with a diagnostic. Both current multiline Info and prior compact Info guards are supported. Official game archive and pool bytes were not modified. RAE was read only.

## Preserve the requested baseline

The frozen parent is `artifacts/runtime/ai-v103-preview-20261022/app-builder-output/mac-arm64/BAR.app`. Its existing AI patch and all translation/runtime libraries are unchanged in the new app. New AI audit23 modules and the separately developed performance revisions were not imported.

Current editable native sources already contained later performance work. The retained published v1.0.3 source archives were hash verified, and all source members compared. Apart from release metadata outside the source root, each lane had eight differences. Their exact v1.0.3 bytes were projected into the existing compile commands; 14 affected translation units per lane were rebuilt to private output without reverting shared sources or replacing shared build objects. Both resulting baseline `__TEXT/__text` sections match the corresponding frozen v1.0.3 engine exactly. Then only LuaVFS was recompiled with the two new embedded delegates.

Chobby's initial relink selected the current system's unsigned 128-bit divide helper instead of embedding the original GCC helper. This was resolved by pinning the `_udivdi3.o` member from the existing GCC 16.2.0 `libgcc.a`, retaining its hidden symbol and original placement. The subsequent entire baseline code section matches the published engine. This is recorded in `native/bar-chobby/verified-link-extra.json` and `package-receipt.json`; the first nonmatching link and logs remain as evidence.

The candidate contains 1,217 entries and exactly 11 explained changes/additions: two native engines, four delegate files, two manifests, the input lock, and two app signature-bearing files. Electron launcher code and ASAR are unchanged. Native load commands/rpaths match the parent, packaging preserves each newly built code section, and deep strict signature verification passes. The frozen parent remains exact. The sixteen current performance source pins also remain exact. Both editable native generated headers now contain the new delegates for subsequent builds; their preimages are retained.

## Validation

- Actual-source Lua lifecycle regression: 50 assertions pass. It reproduces uninitialized compositing before the fix, checks the first content fill, preserves one-item warmup, detects ambiguous source layouts, tests idempotence and recreation, and adds no content renders over 120 settled frames.
- Existing canonical/source-provider suite: 28 passed. After updating the immutable header pins, the two affected native helper/table tests pass again, including exact compiled-byte roundtrips and unsynced BAR context guards. The expected intermediate old-pin failure is retained separately.
- Both native engines built, baseline machine code matched, candidate dependency paths and strict signature passed.
- Normal `BAR.app` launch; both applied markers occur in actual game logs. Two games launched through the visible lobby and exited with code 0; the agent issued no game/app quit or signal. The user controlled the starts/exits. The second game's log was retained in full, and the first remains in the captured lobby output and an earlier infolog snapshot.
- macOS recording contains 902 decoded samples over 29.228 seconds. Last loading frame 439 is at 12.333333 seconds; first captured world frame 440 is at 12.350000 seconds (16.667 ms apart). The first frame and subsequent transition were visually inspected. The first three seconds contain 62 captured samples, maximum magenta-like pixel count 60 in the left region, and zero large magenta rectangles. The earlier reproduction had 29,238–39,946 such pixels in five captured frames.
- Comparing normalized `Error:`, `Warning:`, `Failed to load:`, Lua-error and traceback lines with the prior run yields no added/removed messages or count changes. Existing official-content warnings remain; this is not a claim that all earlier AI/content issues are repaired.

The recorder samples are not every engine frame (the first three-second interval has a maximum 675 ms capture gap). Visual qualification covers this primary Lobby startup, not Chobby gameplay, full multiplayer or other Macs. There is no numerical FPS-regression claim. No installation, publication, cleanup, automation or foreign-project mutation was performed.

## Evidence

All task evidence is under `artifacts/validation/startup-magenta-fix-20261023/`:

- `completion.json`, `package-receipt.json`, `input-lock.json`, and parent/candidate inventories.
- `baseline-source-comparison.json`, `native/`, source integration/preimages and `performance-source-preserved.json`.
- `presentation-source-pins.json`, `production-assets/`, `actual-content-fixtures.json`, the two small actual-source fixtures and patched-source diff.
- `panel-lifecycle-test.log`, `native-helper-test.log`, and preserved intermediate failures.
- `runtime/result.json`, `runtime/log-warning-comparison.json`, observed logs and scripts.
- `runtime/world-transition-0439.png` (last loading), `runtime/world-transition-0440.png` (first world), and `runtime/startup-fixed-transition.mp4` (three-second game-only excerpt).

Full recordings include incidental desktop/lobby UI after the user exits. Use the game-only excerpt or reviewed transition PNGs for sharing. The private build scripts are frozen execution records tied to the recorded source/object/dependency inputs, not instructions to rerun against arbitrary later shared build state.
