# Metal4 ICB eligibility repair — 2026-10-26

The local ICB experiment now executes the intended native Metal4 ICB path. The repaired candidate produced 120 actual ICB calls across all 12 positive subgroups, with exact GPU pixels against both the direct-draw oracle and the comparison apps. This qualifies the bounded component fixture. The 20-second battle comparison did not start: the existing CPU quiet gate timed out after 180 seconds, with zero game grants and zero execution receipts. There is no FPS result or in-game ICB coverage claim.

## Cause, origin and repair

The previous local gate treated device feature `pipelineRobustness` as an unconditional reason to reject ICB. This feature allows per-pipeline robustness configuration; merely enabling it is not a request for robust index fetching. Packaged Zink's Vulkan 1.4 initialization forwards the supported feature chain, so this gate was sufficient to exclude otherwise eligible groups. The prior test did not directly capture the runtime rejection fields; the before/after GPU result now demonstrates that the repaired candidate reaches the intended path.

Four product files changed in `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK`: `Commands/MVKCmdDraw.mm`, `GPUObjects/MVKPipeline.h`, `GPUObjects/MVKPipeline.mm`, and the new `Commands/MVKMetal4ICBRobustness.h`. Pipeline construction caches the actual pipeline and vertex-stage robustness requests. Device `robustBufferAccess2`, explicit vertex-input robustness1/2, unknown future robustness modes and missing vertex stages retain the existing draw path. A stage DISABLED override deliberately does not relax an explicit robust pipeline request. Device features and requested rendering behavior are not modified. The other eligibility gates, ICB kernel, 64-bit index-capacity guard, PSO and argument handling remain unchanged.

This is a **local MoltenVK translation-stack experiment repair**, not a demonstrated official BAR/Recoil Windows/Linux defect. The historical source basis is MoltenVK `4efa64888a77eb552d298573016b52a11266ff66`, with qualified runtime revision `f52facf7`; neither identifier alone reconstructs all subsequent local changes. The retained preimages, full candidate source pins and patches provide that basis. Current official MoltenVK reviewed at `5189f8de86ec365860f63bf1da736815cfaea5cd` does not provide this local native Metal4 ICB gate. Relevant Mesa basis is official `45019c28811991cc02f87f0360235b8e4c369155`; the local `9ba10f0aab` aggregate is not an upstream commit. No upstream PR was published.

The design follows [the pipeline robustness feature contract](https://docs.vulkan.org/refpages/latest/refpages/source/VkPhysicalDevicePipelineRobustnessFeatures.html), [pipeline/stage robustness configuration](https://docs.vulkan.org/refpages/latest/refpages/source/VkPipelineRobustnessCreateInfo.html), and [indexed indirect draw validity](https://docs.vulkan.org/refpages/latest/refpages/source/VkDrawIndexedIndirectCommand.html). [Khronos issue 2756](https://github.com/KhronosGroup/Vulkan-Docs/issues/2756) and [CTS commit 0157798](https://github.com/KhronosGroup/VK-GL-CTS/commit/0157798207f7f56832e0819342157bb434fac319) are why explicit vertex-input robustness remains excluded. Core robustness1 DEVICE_DEFAULT is admitted for valid, in-bounds indexed inputs; this is not a general implementation or qualification of robust out-of-bounds indexing.

## Build and package

New experimental app: `artifacts/runtime/metal4-icb-robustness-fix-20261026/BAR.app`. Display version remains 1.0.3, designated a local v1.0.4 experiment. ICB defaults OFF; exact `MVK_CONFIG_METAL4_ICB=1` opts in on the native Metal4 lane. Small remains the selected candidate.

An isolated baseline and candidate each compiled 30 affected translation units, preserving the shared build/raw output. The baseline `__TEXT,__text` matches frozen Small; this is not whole-binary equivalence. Both engine binaries and launcher code remain Batch-exact. The app has 1,194 inventory entries and 211 checked dependency edges, with a passing strict nested signature. Its four changed files are MoltenVK, the release-input lock and the two signature-bearing files. An inherited stale Chobby engine hash is corrected only in the new package metadata; engine bytes did not change.

| Item | SHA-256 |
| --- | --- |
| Raw repaired MoltenVK | `51c25ded4681796b2d3c368a06fd96c3950efa3e4493d25fd86f76348cb2e5c7` |
| Packaged repaired MoltenVK | `8f4410802ca76ad66ce1509c3fdfd5418b21fc640e1f25c9bccea097f3b29e60` |
| Raw/package executable text | `f9f87c25626760eb8e725724ecfef5456f271835648b206ccbda1c184f48f7b4` |
| Repair patch | `88eec426eaab783c24cf6430d40711759aaa37ed9f97f0f1baf5cd20eb825174` |

## Validation

CPU validation passed: 791 robustness checks under ASan/UBSan, 16,438 existing policy checks, 33 environment checks and 580 checks through 248 invocations of the actual MSL body in a CPU adapter. The regression compiles the actual constructor/draw assignments and fails with the old capability gate. Applying the retained repair patch to the preimage projection reproduces all four changed product files exactly.

Each GPU arm used a fresh process/cache and the packaged runtime. The fixture covers u16/u32 indices; triangles, lines and points; two vertex layouts; signed baseVertex/baseInstance; empty draws; ordering; argument offsets/strides; buffer uploads/growth/shrink/deletion; depth, blending and scissor state. DrawID cases retain fallback. All corresponding image and direct-oracle hashes match across arms.

| Arm | Exact pixel cases | Actual native ICB calls | Native Metal4 completions |
| --- | ---: | ---: | ---: |
| Batch, ICB off | 240 / 240 | 0 | 0 → 961 |
| Repaired candidate, ICB off | 240 / 240 | 0 | 0 → 961 |
| Repaired candidate, ICB on | 240 / 240 | 120 | 0 → 961 |

The actual driver class was `AGXG16XFamilyRenderContext_mtlnext`. Raw and experiment-label entered/returned counts all equal 120; command range lengths total 480 logical records. Each of the 12 positive subgroups passed 10/10. The 120 DrawID fallback cases produced zero ICB calls. A process-local forwarding counter observes the native method; separate completion counters and completed pixel readback establish more than method entry alone. This counter was excluded from the prepared timed game runner. New errors were absent; the same two existing Mesa feature warnings appeared in all arms.

The first expanded fixture attempt stopped after 168 exact cases because its scissor fully clipped a line oracle. Independent review confirmed the fixture geometry issue. The old script, partial result and error remain preserved. A separately named v2 fixture changes that scissor rectangle; all three arms use this same corrected fixture. It does not alter product code to satisfy the test.

## Deferred battle measurement

The prepared comparison was Batch/ICB-off followed by the repaired candidate/ICB-on, at most two games, each with 5 seconds warmup and 20 seconds measurement. It retains the same seeded armbull battle, private fresh profiles/caches, native Metal4, hidden real fullscreen 1512×950, Ultra, AA off, Spring, VSync off, diagnostics off and allocator32. Those are prepared conditions, not actual gameplay observations in this round.

The input-idle requirement passed throughout observed readiness checks: 977.69–1,159.00 seconds. CPU quiet did not pass. After deduplicating cached rows by `CPUSampledAtUnix`, 14 samples showed summed process CPU 55.8–91.0 against the existing below-50 threshold; `opendirectoryd` reached 51.7. These are summed per-process samples, not normalized whole-machine utilization. The runner timed out normally before any game, with no automatic retry. No FPS, frame-time or gameplay quality result is available.

All 81 screen/power observations had thermal0 and low-power mode off. Screen idle returned from temporary0 to its original900, and the owned awake assertion was released. Zero grants and zero receipts are retained in the final review. Background services were not stopped, and power configuration was not changed. The R/Small automation remains PAUSED. No candidate promotion, installation, publication or app/recovery-data cleanup occurred.

## Limits and retained evidence

The positive test is an offscreen GL→Zink→Vulkan→native Metal4 component qualification, not BAR gameplay, multiplayer, Chobby or other-Mac acceptance. Native dynamic-stride PSO selection was not separately captured. Explicit Vulkan pipeline/stage robustness fallback has CPU coverage but was not directly exercised by this GL fixture. Textures/samplers, queries, multiview, memoryless attachments, tessellation, primitive restart, indirect count, zero divisors, robust out-of-bounds behavior and parallel in-flight lifetime remain outside this qualification. Fifteen-second CPU samples cannot establish complete CPU/GPU/clock control.

Actual ICB use and share in a game remain unmeasured. Enabling the environment flag alone would not prove in-game use. A later successful battle comparison can establish observed app performance, but one pair cannot establish a general speedup or isolate ICB causality without route coverage evidence.

Evidence is under `artifacts/validation/metal4-icb-robustness-fix-20261026/`: authorization; source preimages/pins and repair patch; source/design/CPU reviews; baseline/candidate build completions; package receipt/inventory; fixture correction; three v2 GPU reports and `gpu-review.json`; `performance-deferred-summary.json`; stopped runner/screen/input logs; `final-independent-review.json`; and the root `completion.json`. Earlier preparation and zero-ICB test records retain their historical results. Selected Small, Batch comparison, the previous zero-ICB candidate and the new repaired candidate are retained.
