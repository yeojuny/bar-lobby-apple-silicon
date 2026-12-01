# Independent custom-diagnostics exclusion review — 2026-10-15

No actionable functional finding in the frozen ten-file production patch and four existing-fixture changes. The patch is suitable for the authorized **latest68cc functional base with `MVK_ENABLE_CUSTOM_DIAGNOSTICS=0` shipping build**. This is a source/CPU review, not final binary acceptance or an FPS improvement claim.

The reviewed completion is `probe-removal-implementation/completion.json`, SHA `5b9d75a71bfe5733e42c7c2530822fe713bfb689848e487fc7e8a54a53ae32d3`. I independently matched all ten current production hashes, four fixture hashes, thirteen indexed receipt hashes and both patch hashes. All ten before files match the preserved 68cc source; the other twelve files from the original 22-file core audit remain byte-identical to 68cc. Full hashes are in the companion JSON. I made no source/fixture changes and ran no build, CPU fixture, GPU or game during this review.

## What is excluded

`MVKBackendTimeline.h:7–8` defaults the explicit switch to zero. The entire R46/C1/capture-epoch implementation in `MVKBackendTimeline.cpp` is inside that switch; the OFF header supplies inline null getters and inert scopes. It has no collector allocation, clocks, TLS, sidecar/control-file access, helper or environment opt-in. This is actual compile exclusion of the implementation, not only an environment default.

The same switch excludes the independent 300-bin cost collector, optional queue/batch encoding aggregates and log emitters, encoder `_metal4Stats` storage/reset/delivery, weak diagnostic queue references, semaphore/fence diagnostic atomics, timing-only callback captures, and range host-timestamp storage. `MVKCommandBuffer.h:322–328` returns null in the OFF branch, allowing existing guarded draw/binding counters to compile away without modifying the functional command paths. Common Metal3 recording/dispatch/replay/wait hooks are explicitly gated too.

Zero-valued diagnostic identity fields and empty compatibility APIs remain intentionally. Functional resource/pool accounting (including memory admission's idleBytes), native completion counts, real errors and one-time route activation remain. Upstream performance tracking is outside this custom-probe scope. Do not describe this as removal of every counter or zero runtime bookkeeping cost.

## Synchronization and ownership boundaries checked

- `MVKSync.mm:264–286` keeps actual `addSemaphore`, `_blocker.wait(UINT64_MAX, true)` and `removeSemaphore` unconditional. Only diagnostic start/finish values and recording are gated. Real fence/semaphore sitter loops, signals, timeout arguments and return paths remain intact.
- `MVKQueue.mm:120–153` keeps execute and its autorelease pool outside the diagnostic guards. The native/legacy error and completion handlers remain registered. Legacy visibility retirement, result propagation and final `finish()` remain unconditional (`1172–1198`, `1212–1247`); presentation completion still calls finish (`1446–1470`). Measurement-only callback captures disappear.
- `MVKMetal4Submission.mm:2784–2791` retains mandatory rangeFeedback allocation/counts while excluding only rangeCommitHosts. Ordinary, following-range and tail feedback handlers are still installed and call the same functional recordFeedback path (`2838–2894`). OFF omits only timing parameters/capture payload.
- The actual feedback duplicate/phase checks, group error publication, queue quarantine, remaining-range updates, wait notification and retirement are retained (`1664–1737`). `retireIfReady` (`1469` onward) still releases GPU references, delivers handlers, recycles proven storage and clears ownership in the original order. Only timestamps/spans around those actions are removed.
- Native counter-event signal/wait barriers, residency commit, work/range/tail commits, semaphore and drawable signals, presentation, counter-proof update and submitFinished publication remain outside diagnostic guards (`2900–3019`). The S1 owner/lock layout, R1/R2 lookup reductions, R4 empty group skip, R5 exact-hit proof reuse, descriptor OOM/capacity logic and timestamp/query/upload correctness changes are retained.

The implementation caught and corrected an initially overbroad semaphore guard during its pre-test self-review; that history is recorded. The frozen code has the correct unconditional boundary, and the shipping-mode CPU hook fixture asserts actual add/wait/remove exactly once.

## Existing test evidence and its scope

The receipt contents support **8090 ASan/UBSan checks and 7194 TSan checks** in the current exact-source counter-completion fixture. Both compile modes retain 3306 regression checks / 24 feedback permutations and 74 singleton checks / 12 cases. Range tests retain all functional commit/feedback/retirement assertions: OFF 211, ON-off 223, ON-legacy 231, ON-stats 231, ON-C1 223; the additional OFF+runtime-envON case also passes 211 without collector output. Different counts reflect explicitly excluded field assertions, not missing functional cases labeled as passed.

The indexed checks also show 14 initial syntax combinations and two final submission syntax checks; R46 diagnostic-ON 7; C1 diagnostic-ON 60 (15 runtime and 45 analyzer cases); R44 ON 26 and compiled-out 3. Latest C1 compile=0 runs with runtime flags 0 and 1 assert no collector output or hook allocations/clocks/IDs, while the actual blocker operations still happen once. Positive diagnostic tests use explicit `=1` in their recorded compile bindings; old default wrapper commands without that binding are not the positive-test recipe after the shipping default change.

The four fixture changes are bounded: exact guarded-source extraction; counter-prefix shim shape matching current source; hook array capacity expanded from 4 to 6 with stronger OFF assertions; and advancing a synthetic CPU timestamp until its artificial interval is positive. No production clock or timeout was changed, and the analyzer's positive-coverage requirement was not weakened. Counter fixture guards wrap only assertions on fields removed at compile=0. Compile=1 retains those assertions. R44 compile=0 rejects collector cases rather than silently passing them.

The stale pre-68cc r49/r47 lifetime fixture still fails to compile because it names removed APIs; that failure is preserved and is not claimed passed. The current counter fixture supplies its own bounded CPU lifetime coverage. The old C1 array-overflow and tied-synthetic-clock failures are likewise preserved. No native runtime/GPU coverage or historical pass count transfers from these CPU results.

## Final artifact boundary

Root can proceed with the already authorized single build. Freeze diagnostics=0 consistently across every translation unit and every fixture consuming layout-sensitive headers. The shipping library still needs its actual implementation/string/storage absence check and the authorized native/lifetime/rendering/route checks. EnvON must fail to reactivate the excluded collector; missing timing output is an explicit absence result, not capture coverage. Keep real pixels, counters used for lifetime, errors and normal-exit predicates unchanged.

The user chose an unsigned experimental prerelease. Prior actual Scav/public multiplayer and shield evidence remain valid in their original scope; new source/build identity does not inherit new game counts. Long-session/NoGS/new-peer qualifications and historical slow measurements remain disclosed. No additional benchmark or source redesign is requested by this review.
