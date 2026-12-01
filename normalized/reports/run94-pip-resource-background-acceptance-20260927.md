# Run94 PIP resource correction: background acceptance, 2026-09-27

## Outcome

The candidate passes the bounded PIP ownership/resource check in the actual Lobby game renderer. Twelve standalone PIP open/close cycles no longer retain one closed widget per cycle or leave the extra last closed widget behind. This is not blanket graphics, performance, history-rewind, multiplayer, or Chobby runtime acceptance.

The protected runnable Lobby/Chobby pair and the user's normal settings remain unchanged. The candidate has not been promoted.

## What changed

1. Raw widgetHandler global APIs now receive the widget owner explicitly. Shutdown unregisters only names still owned by that instance. Previously, each cycle retained 11 incorrectly keyed callbacks and their widget.
2. Shared history capture callbacks transfer to a surviving PIP/minimap. The history module is loaded into a service-only environment, preventing its method environments from retaining its original widget loader. Recorded history is preserved.
3. Existing private GPU resource retirement remains deferred to the survivor's safe Update boundary, with final-owner cleanup retained. No production forced-GC workaround was added.
4. The permanent generation recipe, both lane payloads, manifests and candidate signature contain the correction. Engine/runtime/NoGS geometry and synced content are unchanged.

Policy: `run94-official-ui-parity-store-ownership-v4`.

Both lane PIP SHA-256: `6da4c6092f90f700f0632dc72c02ac75e9925d2ab1cfd555dd4d2d4d397a577e`.

Source correction and CPU evidence (project path `artifacts/validation/run94-official-ui-parity-20260925/pip-store-owner-fix-20260927.md`).

## Measured result

Actual rendered game: `Shore_to_Shore_V3`, Lobby engine `2026.09.10-0-g694e9df7`, paused simulation frame 240, minimap active, private 960x600 window and null audio backend.

| Stage | Observation after diagnostic full GC |
| --- | --- |
| Before ownership corrections | Approximately 22.4 MiB retained per standalone PIP cycle in the earlier four-cycle test |
| Global-owner correction alone | Repeated growth stopped, but approximately one closed PIP, 22.45 MiB, remained |
| Global + shared-store ownership corrections | Baseline 92.128876 MiB; after 12 cycles 92.198013 MiB; total difference 0.0691375 MiB, about 70.8 KiB |
| Final correction, first close to twelfth close | 92.177612 to 92.198013 MiB; no instance-sized accumulation |
| Global API ownership | 11 names closed, 22 open, 11 closed; wrongly keyed function entries always zero |
| Deferred resource queue | Zero at all settled samples; minimap remained present and draws advanced |

The collector's immediate `gcAfterMiB` is used above. The delayed sample field `luaMiB` includes allocations after collection and reported a separate baseline-to-final difference of 0.03685 MiB. These are different sampling moments, not contradictory readings.

Explicit collection distinguishes retained live objects from uncollected temporary allocations. It is diagnostic-only and is not installed in ordinary gameplay. A small residual delta does not establish that every allocation is leak-free.

Process RSS varied and ended lower, but it is not GPU allocation accounting. Sampled FPS ranged from 16 to 142 while the user continued other work; this is not a controlled FPS benchmark or proof of a performance uplift. The original, larger-window run must not be treated as a directly comparable RSS/FPS baseline.

## Background execution and the detected focus defect

One intermediate final-candidate attempt was aborted automatically after the private diagnostic launcher became frontmost. Its observed activation policy was accessory (1), not prohibited (2). That interrupted attempt is not a successful background acceptance.

The private launcher had called `dock.hide()` immediately after setting prohibited activation. Electron's DockHide implementation transforms a process into a UIElement application, whereas prohibited is the policy that disallows activation. The diagnostic call was removed, prohibited was reaffirmed on ready, and a before-game gate plus continuous policy checks were added. The native game path still uses its existing SDL nonactivation hints and private windowed settings. The actual trigger for the intermediate activation was not separately traced. [Electron DockHide implementation](https://github.com/electron/electron/blob/main/shell/browser/browser_mac.mm), [activation-policy API](https://github.com/electron/electron/blob/main/docs/api/app.md).

This change is confined to the private diagnostic clone and its builder/runner. Production launch/fullscreen behavior is not changed.

- Launcher-only qualification: 12 foreground checks and 6 active policy checks passed.
- Final 12-cycle real-game run: 161 foreground checks, including cleanup, and 143 prohibited-policy checks passed.
- No foreground activation was observed in the final run. Sampling does not prove zero-latency isolation.
- No mouse/keyboard input or screenshot of the user's foreground application was used.
- The test and its owned processes were terminated through the diagnostic cleanup path.

Do not reuse `open -g`, Dock hiding, or a single prior successful run as sufficient proof of background safety. Future runs must retain the private-path restrictions, pre-game policy gate, continuous foreground/policy guard and owned-process-only cleanup.

## CPU and package evidence

Both lane tests cover 100 shared-history owner cycles, multiple PIPs, first store creator departure, enabled/disabled history, selection re-snapshot and actual history serialization through mocked I/O. Existing private-resource mocks cover 500 cycles per lane and 14,084 total handle releases without duplicate/foreign releases.

These CPU tests use Homebrew Lua 5.4.9 and mocked engine/GL services; they do not replace game acceptance. The final real-game run additionally exercises the new ownership code under the actual engine Lua environment, but not every CPU-tested history scenario.

Candidate source/package/policy hashes, 106 managed overlay entries, eight pinned content dependencies and ad-hoc signature checks passed. Engine inventory (337 entries), runtime inventory (253 entries) and original launcher ASAR are unchanged. The private launcher ASAR is deliberately different.

Delegation: GPT-6 Astra/high handled shared-store ownership and CPU tests; GPT-6 Sol/high refreshed the private clone. HQ handled background isolation correction and real-game acceptance.

## Evidence, rollback and remaining boundaries

- Machine-readable acceptance (project path `artifacts/validation/run94-official-ui-parity-20260925/pip-resource-background-acceptance-20260927.json`)
- Final resource samples (project path `artifacts/validation/run94-official-ui-parity-20260925/gc-resource-20260927-1790569844063.jsonl`)
- Final foreground/policy guard (project path `artifacts/validation/run94-official-ui-parity-20260925/background-guard-1790569841102.jsonl`)
- Launcher-only qualification (project path `artifacts/validation/run94-official-ui-parity-20260925/background-guard-1790569817819.jsonl`)
- Aborted focus-violation attempt (project path `artifacts/validation/run94-official-ui-parity-20260925/background-guard-1790569525335.jsonl`)
- Archived game log (project path `artifacts/validation/run94-official-ui-parity-20260925/store-owner-background-20260927-infolog.txt`)
- Private clone refresh verification (project path `artifacts/validation/run94-official-ui-parity-20260925/focus-policy-fix-20260927/clone-refresh.json`)

Source/global-owner rollback files are under `artifacts/runtime/run94-official-ui-parity-20260925/global-ownership-fix-20260927/previous/`. Shared-store rollback files are under `store-owner-fix-20260927/previous/` in the same runtime directory. They are narrow snapshots, not whole-app clones; restored package payloads require re-signing. Private background-helper preimages are under `artifacts/validation/run94-official-ui-parity-20260925/focus-policy-fix-20260927/`.

The game log is not globally clean: it includes Nano/Energy Explosion geometry-stage compile failures followed by no-GS fallback attempts, duplicate-widget diagnostics and other content/config warnings. This check does not prove those unrelated paths correct or establish them as regressions. No synced Nano/Energy Explosion code was changed.

Still separate: visual before/after acceptance, the deferred PIP history rewind correction, live Chobby coverage, cross-platform simulation desync and final candidate promotion. The resource result does not close those work items.

