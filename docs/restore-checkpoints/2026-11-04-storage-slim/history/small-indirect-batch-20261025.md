# Small + GPU indirect argument buffers — 2026-10-25

The authorized four-game retry completed. Small remains the selected local candidate. The new Batch app preserves multi-draw arguments in a GPU buffer, passes the scoped correctness checks, but **does not demonstrate a speedup in this 20-second battle**: Small weighted **68.67253 FPS**, Batch **68.51574 FPS**, change **−0.22831%**. Batch remains a separate experiment; there is no publication, installation or automatic further run. R/Small automation `bar-2` remains PAUSED.

## Scope and retained apps

- Selected baseline: `artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app` (Small).
- Latest experiment: `artifacts/runtime/small-indirect-batch-20261025/BAR.app` (Small + Batch).
- Both display **1.0.3**; they are local **v1.0.4 experimental candidates**, not a new public release.
- This change affects the primary Lobby engine, `2026.09.01-24-g01efdf4 master`. The Chobby lane and Small Mesa/MoltenVK runtime bytes are unchanged. Other quality-integration work, AI, naval/index33 work and RAE apps are not included by implication.
- Human selected Small for the already measured reduction in allocations. The previous R/Small short comparison did not establish an FPS benefit; that remains the basis of the Small decision.
- Active experimental source contains Batch, while the selected runtime pointer remains Small. The common build tree and frozen Small app were not overwritten.

All task evidence is under `artifacts/validation/small-indirect-batch-20261025/`. `authorization.json` and `retry-authorization-and-delta.json` retain the human decisions. The latter is a preparation-time record with gamesExecuted=0; the completed four runs are in `performance-retry1/outcome.json` and `performance-analysis.json`.

## Implemented change and origin

`rts/Lua/LuaVAOImpl.{h,cpp}` and `rts/Rendering/Models/3DModelVAO.{hpp,cpp}` now use the new `rts/Rendering/GL/IndirectDrawCommands.h` for their two batched Submit producers. The owned buffer is created lazily, uploaded for every nonempty submission, then supplied to `glMultiDrawElementsIndirect` at offset0/stride20. The previous indirect-buffer binding is restored. Command order, count, baseVertex, baseInstance and zero records are retained. Immediate model submission and Lua direct DrawElements remain byte-identical.

Equal-size uploads still replace storage; the existing VBO wrapper cannot be substituted blindly because its target support and equal-size allocation behavior differ. Ownership moves and Delete are explicit. The helper does not add per-draw global GL error queries or a second buffer allocation. Allocation failure after GL BufferData follows the existing renderer error policy; a new recovery policy was not added.

The exact selected Recoil commit is `01efdf43121dfd40d105649ef7eb89a8804662d9`. Official current master checked for this work is `d4615ea62c4b00492dbeb27ca3f86e449255c20b`; both still pass CPU pointers in these batched producers. Selected/current LuaVAO blob is `d350a8fc016da4cbe77efabf2fb7aee05d41aedd`; current ModelVAO blob is `94cc62e1dda607d6b73c1eb189c7b102a7892cc9`.

Classification: **common Recoil producer optimization motivated by graphics-translation overhead**, not a demonstrated regression introduced by this macOS port. Shared source is not proof that Windows/Linux users experienced a defect. The appropriate upstream target is RecoilEngine. `engine-change.patch` is a local experimental patch, not a published PR. Preimages and exact candidate source pins are retained.

Official issue/PR review is recorded in `origin-review.json`:

- [Recoil PR3244](https://github.com/beyond-all-reason/RecoilEngine/pull/3244), head `59d37bc10570cb0b0d053735021ec0e155a3c0b4`, proposes a new Lua GPU command-buffer API. It is related but does not replace existing Submit in the selected/current source.
- [MoltenVK2788](https://github.com/KhronosGroup/MoltenVK/pull/2788), merged `df94d24c1c515eb9c6f89f82a965201e2fc43254`, and [2790](https://github.com/KhronosGroup/MoltenVK/pull/2790), merged `4aaf714aa1b3e78e26ecfcefa9c75e9a576c500b`, reduce repeated finalization in indexed/nonindexed multi-draw. Both are already present in the local legacy implementation; no duplicate port was made.
- [DrawID fix2749](https://github.com/KhronosGroup/MoltenVK/pull/2749), [CPU encoding discussion2487](https://github.com/KhronosGroup/MoltenVK/discussions/2487), [issue1796](https://github.com/KhronosGroup/MoltenVK/issues/1796), and [ICB eligibility2247](https://github.com/KhronosGroup/MoltenVK/issues/2247#issuecomment-2146366009) were considered. Bounded official Mesa searching did not locate an exact fix; this is not proof none exists.

This is **not Metal ICB**. The tested path keeps a Vulkan indirect group together, but MoltenVK still encodes individual Metal records on the CPU. Generic fallback paths can still split work. No claim is made that all game GPU commands collapsed into one or that game-wide command counts fell by a measured percentage.

It is not logically guaranteed to be faster: replacing CPU-pointer arguments adds buffer storage/upload and binding-save/restore work. The benefit depends on how much producer/translation splitting that removes in the actual workload; the remaining per-record Metal CPU encoding still costs time. This is a possible tradeoff, not a measured attribution of the observed−0.23%. No game-wide call-count instrumentation was added, so the number and size of groups affected in this armbull battle are not established.

## Build and package isolation

An exact baseline reproduction preceded the changed build. Eleven affected translation units were compiled into separate evidence directories, while 441 shared link inputs remained unchanged. The baseline executable `__text` hash `224f7ba8cbe781338e25917b9af397f0622dce81f6a0c7f37ba43d8ff3eacd47` matches frozen Small; this avoids accidentally absorbing unrelated startup-magenta source changes.

The candidate `__text` is `1282ad3196d320bcb3a2779af2deba2ebeaa98e7906f434c4339acabf818acca`. Packaged primary engine SHA256 is `3487543f97fe50b269147831cf4292339a5005938722e9942943586d774bdfda`. Strict nested signature and 211 dependency closure edges pass. The 1194-entry app differs only in the primary engine, input lock and signing records; launcher code, Chobby engine and shared runtime are unchanged. See `baseline/completion.json`, `candidate/completion.json`, `package-receipt.json` and both full app inventories.

## Correctness and quality evidence

The CPU fixture includes the actual production helper and passes **105 checks / 7 submissions / 7 uploads**. It checks storage replacement, arguments, order, empty/rejected inputs, restoration and ownership with mocked GL; it does not execute the GPU.

The separate offscreen fixture loads the actual Small EGL/Zink/MoltenVK stack. **All 20 GPU-buffer cases pass exact pixel and storage checks**, covering DrawID, baseInstance, signed baseVertex, firstIndex, order/overlap, zero records, offsets/stride, equal/smaller/growing uploads and recreation. Native Metal4 completion advances0→116. Tracing shows exactly one `vkCmdDrawIndexedIndirect` in each of the20 GPU phases; the old client-pointer phases emit2–5 `vkCmdDrawMultiIndexedEXT` calls. Trace was disabled for timed games. See `gl-quality-v2/gl-mdi-quality.json` and `gl-quality-v2.log`.

The old pointer route also exposes a **DrawID-only discrepancy in this fixture**: nine baseline cases fail their red-channel ID oracle while geometry/base-instance/base-vertex/order channels match. All20 candidate cases match the independent oracle. Exact layer ownership of the baseline discrepancy is not proven, and this does not establish a Windows/Linux bug. Original fixture failures remain intact; v2 explicitly identifies the narrow old signature rather than relaxing candidate expectations. The old zero-count pointer-loop caveat is kept separate from candidate zero-record coverage.

The GPU fixture does not invoke the C++ helper, so component-pixel/trace evidence and actual app integration are distinct. All four post-measurement game images were viewed; the captures show battle units still present before official cleanup. Units, team colors, healthbars, explosions/fire/smoke, terrain, water and UI are visible, with no obvious new magenta, gross missing geometry or corrupted rendering. These are visual smoke checks, not exact same-frame whole-game pixel equality. Capture was requested at simulation frame991 after timing ended; actual screenshot frame equality is not established. PNG size1512×982 includes a32-pixel top area; actual engine viewport is1512×950. Startup transitions, full multiplayer, Chobby gameplay and other Macs are not newly qualified.

## Four authorized 20-second battles

After input was detected during the first attempted Small measurement, the runner stopped and preserved `performance/`; its67.39326 FPS is **excluded**. Human explicitly authorized **“4회 다시 진행”**. The retry order was Small → Batch → Batch → Small, with no automatic retries. There were four completed retry games, plus the separately excluded first attempt.

Every retry uses a new private profile/cache, official `luarules benchmark armbull armbull 80 8 1400`, seed7654321, Seths Ravine Remake1.3.1 and BAR test-31671-ad2e1b7. Workload starts at simulation frame240, then5seconds warmup. All four measured windows are frame391→991 (600simulation frames), requested/actual speed1 at start/end. Ultra settings were verified; AA and VSync off, Spring camera, hidden actual fullscreen1512×950, diagnostics off, native Metal4 actual completion proved. AC, LowPower=false and thermal0 observations passed.

FPS is the engine draw-frame delta divided by monotonic elapsed time, **not physical display presentation FPS**.

| Order | App | Draw frames | Seconds | FPS | p95 interval ms | p99 interval ms |
|---|---|---:|---:|---:|---:|---:|
| 1 | Small | 1374 | 20.0100 | 68.66566 | 18.511 | 29.706 |
| 2 | Batch | 1370 | 20.0100 | 68.46577 | 18.445 | 29.259 |
| 3 | Batch | 1372 | 20.0100 | 68.56572 | 18.387 | 30.408 |
| 4 | Small | 1374 | 20.0060 | 68.67940 | 18.415 | 30.864 |

| App | Games | Total draws / seconds | Weighted FPS | Relative to Small |
|---|---:|---|---:|---:|
| Small | 2 | 2748 / 40.0160 | 68.67253 | baseline |
| Batch | 2 | 2742 / 40.0200 | 68.51574 | −0.22831% |

Batch2 vs Small1 is−0.29112%; Batch3 vs Small4 is−0.16552%. Both pairs have the same sign. This short, nonisolated sample demonstrates no performance improvement; it also does not establish a general regression of this size. Interval tails fluctuate and do not substitute for a gain claim. This armbull scene does not represent every model/instance pattern or late-game workload.

## Condition review and observation limits

The human's immediate manual-test direction waived pre-arm CPU/input quiet waiting. During-window input observations remained mandatory and passed for all4; no input boundary failure was ignored. Each host Unix envelope is about28seconds and conservatively contains warmup, measurement, post-timer capture, STOP and result polling. It cannot be described as the exact20second measurement interval.

CPU samples were deduplicated using `CPUSampledAtUnix`, not repeated observation timestamps:

| Run | Unique samples inside host envelope | Notable observed non-game process maxima | Spotlight in retained top-process samples | Nonzero thermal observations |
|---|---:|---|---|---:|
| 1 Small | 2 | duetexpertd95.8%, WindowServer35.9%, opendirectoryd13.5% | none observed | 0 |
| 2 Batch | 1 | opendirectoryd22.0%, WindowServer19.9% | none observed | 0 |
| 3 Batch | 2 | WindowServer18.8%, opendirectoryd11.7% | none observed | 0 |
| 4 Small | 2 | WindowServer24.8%, Codex Service6.0% | none observed | 0 |

All-process CPU includes `spring` itself. These are approximately15second top-process samples, not full background accounting: no Spotlight entry does not prove zero indexing, and short spikes/GPU/clock/energy effects were not controlled. Run1 also demonstrates that the machine was not fully idle. No other service was terminated or power setting changed. Detailed samples and inclusive existing engine profiler deltas are preserved in `performance-analysis.json`; profiler totals overlap and can include GPU waits.

All4 native games exited gracefully and returned to Lobby. Existing host cleanup finished its owned app/helpers; no claim is made that every app/helper used the native game's normal-quit path. Every receipt reports protected inputs unchanged and remaining owned processes0. Screen saver idle time900 was restored and owned awake protection released; `screen-guard.json` records both. The original R/Small automation remains PAUSED.

Independent execution review rechecked201 hash references across116 unique files with0 mismatches, all4 input windows and the four images. After stripping time/frame prefixes, the29 warning/error lines in each run have identical multisets; no MoltenVK error or Vulkan trace line was found in timed logs. All179 screen observations have thermal0/LowPower=false. A post-run read-only process check also found no remaining owned game/launcher or previous guard/awake process. This is execution/evidence review, not promotion approval.

## Retired obsolete apps and recovery

Under the human's explicit “record obsolete work, delete apps, keep latest and baseline” request, the disclosed exact14 obsolete performance app roots were removed after history/recovery/dependency checks. This supersedes older local-app holds only for these exact14. **Small and Batch remain**; other product/quality apps, active source/build inputs, raw evidence, user state and42 transfer payloads were outside this selection.

`retention/selection.json` and `retention/description.md` identify each purpose/path: P123, P123+B, descriptor, C, D, lookup-only, stats-only-off, E32, E64, Q, R-combined, group-locator, combined-group-locator and R. Existing recovery checkpoint `ff8908bcdf75b28ef9ce24bef0e654be72a9b46f` had anonymous1095file/30overlay certification; retained local recovery payloads were checked. Small→R requires the retained3payload/6,800,606byte overlay. Historical recipes naming retired apps now require the recorded materialization procedure.

Exactly16,240 leaves and9,772 empty directories were removed;476 Markdown files were preserved intact, and14 parent directories remain. Small/Batch full inventories,46 protected source pins, launcher state and42 payload hashes match before/after. Independent retention review passed. No completed selection should be rerun.

Logical removed bytes:7,921,545,074. Whole-volume available space changed164,387,934,208→164,542,697,472, an observed **+154,763,264bytes (~155MB)**. This is not isolated causal reclaim, and7.92GB is not physical space saved.

## Decision

Step1 implementation, scoped quality verification and authorized before/after comparison are complete. Keep **Small selected** and **Batch as the latest separate experiment**. There is no demonstrated FPS gain to justify promoting Batch as a performance improvement. True Metal ICB, GPU visibility compaction and broader workload validation are outside this completed change. No additional games or automation execution are queued.
