# r33 independent integrated review — 2026-10-03

**No outstanding actionable findings in the final frozen scope.** Reviewed the four changed production files against immutable r32 `artifacts/validation/metal4-vulkan-integration-20261002/r32/core-inputs.tar.gz`, the added foundation fixture, and the CPU-owner branch-check receipt. Reviewer performed no production edit, build, test, GPU or game execution. No r32 fused-default change, broader host-container optimization or performance acceptance is included.

## Complete-overwrite primitive helper

`Commands/MVKCommandBuffer.h:279–285` exposes a named primitive-conversion-only accessor. Its implementation (`.mm:465–478`) fixes limits to `{5,0,0}` and suppresses only the reused helper's clear. The generic accessor still requests clearing. Application compute-binding invalidation remains unconditional at acquisition; fresh tables are initialized normally; the cache is still per command encoder and reset for every encode. Submission/pack leases, retirement reset, residency and GPU snapshots are unchanged.

The only draw change is the accessor call at `Commands/MVKCmdDraw.mm:196`. Existing slots0–4 setters, resource retention and final bind are unchanged, sequential and short-circuited. A failure returns through `failMetal4Encoding` before pipeline dispatch (`:198–209`); no partial binding can dispatch. This applies to the shared conversion helper with complete bindings, including planned/direct/indirect conversion, without changing their counts/topology/kernel selection. Other helper users retain their old behavior.

The new `tools/tests/metal4-native-foundation.mm:1083–1154` case independently checks two unchanged/three changed addresses produce three writes, versus ten writes for clear+rewrite; it queues distinguishable outputs to verify argument-table snapshots, restores a primary table, and rejects an invalid fifth binding without dispatch while checking untouched output guards. Its comments correctly distinguish this wrapper-level GPU fixture from the source-proved real encoder invalidation. All expected arithmetic/offsets and guards are consistent on inspection. There are exactly **21** registered foundation cases; the result count is dynamic, so no stale planned20 count is emitted. The source receipt says fixtureExecuted=false; this review does not convert it into a pass.

## Same-recording immutable byte hit

A phase-validation issue was identified before final freeze: weak control-block identity alone is not proof that a submission is still Recording. The final `MVKMetal4ArgumentTable.mm:332–344` explicitly keeps the locked `submission.commandBuffer()` phase check. If it returns nil, the original `addResource && setBuffer` rejection/error path remains. Therefore Ended/Submitted/Retiring/Completed hits do not silently write bindings or accept a recycled arena slice.

For a valid Recording hit, the exact cached buffer was already retained and registered by `uploadBytesRange` in this same state, and the table also retains the buffer. No residency removals occur while recording. It is an MTLBuffer, so bypassing repeated registration does not skip texture/drawable-generation obligations. `setBuffer` still validates/restores the exact offset. The old weak owner-identity comparison, mismatch discard, immutable miss upload, byte copy, retained slice, retirement reset and ABA protection remain byte-identical. Concurrent end/record was never made atomic by the old separate registration and setter; the existing serialized recording contract remains required.

Only a duplicate map lookup is removed; **one phase mutex remains**. CPU owner receipt `artifacts/validation/metal4-r33-performance-20261003/inline-byte-cache/cpu-check-receipt.json` records nine passed exact extracted-branch checks with doubles and unchanged inputs. Its stated limits are appropriate: it does not execute full C++/Metal lifetime or GPU behavior.

## Frozen input hashes

| File | SHA-256 |
|---|---|
| `MVKCommandBuffer.h` | `ae828297a49498f90429700b069d40e5d6eaf6d1ba29178c78d2835103facd63` |
| `MVKCommandBuffer.mm` | `354f2a5c5f79048d796ccb1fc44db17b628bdc070215c2922ff884098c5c8dc2` |
| `MVKCmdDraw.mm` | `af0874a2b3c61a5cc25698ab11bf168e492a5beb8dc3ac899ef58b03af93e33e` |
| `metal4-native-foundation.mm` | `02ce0546ce785a030ff46bd6b400bc291cfe4c685d0c19a0b6a0f684033672ff` |
| `MVKMetal4ArgumentTable.mm` | `ad6eca1805f9f35b0f2c34ac9a853adf631477cc79d74a575df65ceb1a089a12` |

All hashes match owner freeze evidence. Parent owns compile/foundation21/integrated conversion/helper restoration and game checks. Reduced binding writes/registration calls are source-established work reductions, not measured frame-time gains.
