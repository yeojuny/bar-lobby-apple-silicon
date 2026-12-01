# r32 independent integrated review — 2026-10-03

**No actionable correctness findings in the narrowly reviewed frozen changes.** Read-only source review against the exact r31 archive, plus byte comparison against the isolated GPU-checked fused kernel. No production edit, compilation, test, GPU or game execution by this reviewer. Protected runtime, engine/content, quality and hidden execution policies remain parent-owned and unchanged by this review.

## Fused restart experiment

- `MVKCmdDraw.mm:119–126,172–180`: exact environment value `MVK_CONFIG_METAL4_FUSED_RESTART=1` only; requires restart, direct arguments, TRIANGLE_LIST, indexed UINT16/UINT32 and actual direct count ≥2048. Default and excluded cases retain the old PSO. No GPU-written indirect bound is used as an actual count.
- `MVKCmdDraw.mm:294–295,398–399,418,938`: planned direct prepass passes the saved primitive state and CPU-known `entry.arguments.indexCount`, with indirect=false; ordinary direct indexed fallback passes `_indexCount`; both indirect paths pass true. Existing validation, scratch ownership, bindings, threadgroup dimensions and dependency behavior are unchanged.
- `MVKCommandEncodingPool.h:191`, `.mm:175–176,281`, `MVKCommandResourceFactory.mm:636–637`: three initialized cache slots map normal/restart/fused to 0/1/2 and all slots retain existing destruction handling. Factory names agree with their keys.
- `MVKCmdDraw.mm:208–218` counts fused use only after the selected dispatch was encoded. Queue totals preserve the field (`MVKMetal4Submission.mm:863,886,899`); this is encoded-dispatch evidence, not proof of a no-sentinel branch or completed draws.
- Old helper/kernel region is raw byte-identical: SHA-256 `de3368e1dbcc8d98afcf3dd221a6d0f33ef928afb824528a7d4c4f5bfa2047c6`. Original restart kernel SHA-256 `896f3b18b81bacbcb0c96bfcb5ec87c4d21bdd370e12e1d2eb757a20e67b09e2`. Inserted fused function matches immutable isolated checked SHA-256 `c9aad410fa5205e9e6f22e317c78613df31cac05762b3ebc9b1549d9c0897e54`; only one additional separator newline lies outside the checked function. Comparison input: `artifacts/validation/metal4-r31-performance-20261003/r31-fused-check/isolated-r30-and-fused.metal` and its receipt. This establishes source identity, not integrated PSO/runtime acceptance or speedup.

## Matched measurement categories

- Legacy presentation reuses its existing completion handler (`MVKQueue.mm:1044–1058`), captures shared collector ownership and records existing GPU properties before `finish()` destroys the submission. Disabled collector adds no timing calls or collector lock/log/allocation. No new GPU command or callback was introduced.
- Only known native queue-present primary batches pass `begin(&error,true)` (`MVKQueue.mm:1074`). `costPresentation` is initialized before state publication (`MVKMetal4Submission.mm:589–597`) and never mutated afterward; feedback reads it while holding a live shared batch. Ordinary callers keep false by default.
- `recordGPU():57–89` checks tail first, then presentation, then ordinary work. Thus present-tagged synthetic tails remain included exclusively in existing tail totals; ordinary and presentation counts do not double-count them. Empty/headless queue-present primaries also keep the presentation classification.
- Schema v2 appends seven presentation fields without moving existing columns. Present-only bins are emitted; ordinary envelopes/latencies exclude present samples. Fixed 300-bin storage, one teardown write, timestamp validity handling and start-bin/full-duration semantics remain. Prepared CPU fixture adds separation/envelope/tail precedence checks; root executes it.

Scope remains paired **purpose/coverage**, not identical GPU instructions: native presentation includes its existing marker/dependencies, and legacy presentation includes its existing command-buffer work. GPU sums are neither busy-union nor frame critical path. CPU command-submit wall spans still exclude presentation CPU work. r31 unequal-coverage GPU values cannot be retroactively split or used to isolate conversion/render cost. A new paired runtime receipt is necessary; this source review is not performance acceptance.

## Frozen inputs

Compared against `artifacts/validation/metal4-vulkan-integration-20261002/r31/core-inputs.tar.gz`. Fused ownership receipt: `artifacts/validation/metal4-r32-performance-20261003/fused-source-integration.json`. All six command-file hashes matched that receipt; four final timing-file hashes matched the CPU owner's freeze notice.

| File | SHA-256 |
|---|---|
| `Commands/MVKCmdDraw.mm` | `6f6dfc8d1183137df84e4d74ffb512c65a89eea49931028085f32f503333f98d` |
| `Commands/MVKCommandPipelineStateFactoryShaderSource.h` | `035f8771aa1596b388f5842321109538b0245dc004fb0dae4b4b2c9317d28867` |
| `Commands/MVKCommandEncodingPool.h` | `f115cb71ee282aaaaa68a71fb3192ec82d3e090ffd0b68401c1a96f2a4ebec07` |
| `Commands/MVKCommandEncodingPool.mm` | `70e9e4ba737b9e5cae83a14e40e4d9bff923f9d6ab0051abe8228a7f36e8a73f` |
| `Commands/MVKCommandResourceFactory.h` | `8e9a918ec40cdb01286277a481cc5a6d881982e9db67d8d631ff1a0742c22ea8` |
| `Commands/MVKCommandResourceFactory.mm` | `eb204e24b32b0ac0ade3001f6bd269ce35696e4a2bf783618fcc29f2b2e24a57` |
| `GPUObjects/MVKQueue.h` | `cc5a43cd5a25000d7aa66733b57000418eb5b8b845e29bd4a258950756289d9a` |
| `GPUObjects/MVKQueue.mm` | `bf4955543d6828387cfc1b1b27d57c6cc4be1c8fcdb62740ff7bb415a7d36f55` |
| `GPUObjects/MVKMetal4Submission.h` | `630257e44d9d5e659d6728e5c3d7d383e819136f5ff420955ee607c998ab9c88` |
| `GPUObjects/MVKMetal4Submission.mm` | `15e824c8df77d7c08826d7b12e6559c5516411313f04117a64cf1ada57939497` |
