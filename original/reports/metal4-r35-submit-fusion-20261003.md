# r35 A — fuse work with its following signal-only submit

Implementation and component validation complete; game performance is not established here. Protected Run95+LuaVBO, Mesa !40962 exclusion, engines, content, CUS/NoGS, quality and settings remain unchanged. The recoverable r34 input is recorded in `backups/runtime/metal4-r35-performance-20261003/backup-manifest.json`.

## Concrete change

Native Metal4 can combine adjacent elements of **one** `vkQueueSubmit` call when the first contains command buffers and no signals, and the second contains signals but no commands or waits. This removes one submission object and primary commit/feedback/retirement unit per accepted pair. The merged unit retains the original waits/stages/values, trailing signals/values, and final-element fence assignment. The existing all-prior completion marker and signal retirement tail remain; no cross-call collection or delay is introduced.

Only absent `pNext` or a sole `VkTimelineSemaphoreSubmitInfo` with matching value counts is accepted. Unknown/chained structures, device-group/protected/performance-query semantics, intermediate signals, extra waits and commandless first elements keep the existing path. Mixed metadata needing manufactured value arrays is also excluded. `VkSubmitInfo2` remains unchanged. Existing constructors copy descriptors and retain semaphore/fence objects before asynchronous execution, so stack-backed merged structures do not escape.

The actual selected Mesa producer is covered: `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_batch.c:696–705` supplies timeline wait values for command-bearing work; `:735–751` supplies the following internal timeline/binary/present signals. Fusion applies when the command element has no separate external signals. This is the bounded producer/consumer correction identified in [the r34 whole-path analysis](metal4-r34-bar-path-meta-analysis-20261003.md), not a claim that every Zink submit qualifies.

Source anchors are `GPUObjects/MVKQueue.mm:115–154` (eligibility), `:172–198` (pair/fence and copied submission), `:750–760` (one optional aggregate increment; retained marker). Paths are below `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/`. CPU owner added `fusedSignalSubmits` to existing opt-in queue statistics. Ordinary launches leave statistics OFF. Legacy Metal behavior is unchanged. Independent source and fixture review found no actionable issue.

## Actual component proof

Root compiled and executed both existing-suite variants with Metal API Validation; all 24 cases passed, build/run exit codes were zero, and `inputsUnchanged=true`:

| Receipt | MAB | Synchronous submits | Passed | Queue-only fusion sum |
|---|---:|---:|---:|---:|
| [full24-r35](../artifacts/validation/metal4-vulkan-integration-20261002/full24-r35/receipt.json) | 0 | 1 | 24/24 | 3 |
| [full24-r35-mab1-async](../artifacts/validation/metal4-vulkan-integration-20261002/full24-r35-mab1-async/receipt.json) | 1 | 0 | 24/24 | 3 |

Each stderr contains 48 `[mvk-metal4-queue-stats]` lines: line44 reports two fusions and line46 one; all others report zero. Summing only those queue aggregates gives **3 per suite**, without adding per-batch or repeated views. There are zero per-batch stats lines. The only non-statistics stderr line announces Metal API Validation; no error or warning was found.

The three new tests exercise actual GPU data and semaphore behavior:

- Mixed binary/timeline signals after a future timeline work wait, prior unfenced queue writes, array overwrite after API return, final-fence readback before idle, cross-queue binary consumption and two binary generations. Native primary completion delta is exactly4 for two prior-work plus fused-pair cycles.
- A fused pair followed by a separate wait-only element. The intermediate timeline completes while the final fence remains blocked; release then gives correct guarded output and exactly2 native completions.
- Six exclusions: intermediate signal, trailing wait, first-element protected-info(false), trailing timeline chained with protected-info(false), commandless first element, and separate API calls. Each retains two native completions, for12 total, while preserving timeline values and data/empty guards.

Both receipts pin raw library SHA-256 `3d37c6385f0f0e7a8bb118c43da6ce8bde62385aa2d994e3ebb03b9a7a61e8aa`. No window or game was used in these checks. The implementation/report worker performed no build or GPU/game execution.

## Frozen identities and limits

| Input | SHA-256 |
|---|---|
| `GPUObjects/MVKQueue.h` | `77a4d223cd84c11de0303e2821e2a13a5bfc79ed62bc76397f1314e20c97e0b4` |
| `GPUObjects/MVKQueue.mm` | `66c49aba70e663bb037dce18ce7c0f58673b8ddd3c288051331cbb0fdd583715` |
| `tools/tests/metal4-vulkan-integration.mm` | `e67a6c97b5d72c14bfd61ee705d3cf36f13eb4f4670f01ed08506689fffdb135` |

The report-time source hashes still match the production/fixture freeze. This report covers r35 A only; the coordinated retirement-cache ordering change has its own ownership/evidence. These results establish bounded semantic correctness and actual removal of primary submission units in the fixture. They do not measure BAR fusion frequency, per-frame cost, FPS improvement, general workload acceptance or promotion. Root's subsequent serial Lobby comparison is separate.

Subsequent root validation completed seven AC Lobby comparisons. Combined r35 improves this fixed-scene draw rate by9.01% over r34 while remaining17.37% below legacy; this does not isolate this individual change. See [combined result](metal4-r35-performance-batch-20261003.md).
