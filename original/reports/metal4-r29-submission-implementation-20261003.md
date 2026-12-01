# r29 native submission changes — 2026-10-03

Implemented in the existing editable MoltenVK lane after the user's explicit implementation authorization. This subtask changed only `GPUObjects/MVKMetal4Submission.h/.mm` and `GPUObjects/MVKQueue.mm`; `MVKQueue.h` remains unchanged. The exact r28 backup is `backups/runtime/metal4-r29-performance-20261003/r28-core-before.tar.gz`. Run95+VBO remains the protected baseline, Mesa !40962 is excluded, and no engine, content, settings, app, or acceptance ledger was edited here. This agent did not build, run GPU tests, or execute the game.

The changes reduce identified repeated work. They do not establish an FPS improvement or identify the dominant r28 bottleneck. Root owns the combined build/validation and its eventual result receipts.

## Implemented

**One ownership/residency identity map per submission.** Previously, even a repeated resource took the batch mutex, fetched its device, probed separate retained-object and residency sets, tested the texture protocol, and potentially searched the drawable registry. The new map records retention and residency separately in one entry. Already resident buffers return after one lookup; their retained object cannot be destroyed/reused or switch devices. A resource retained only as a general object still takes first-time device validation and residency registration. The existing recording-phase check and caller's live-resource lock handoff remain.

**Generation-aware drawable lookup.** A texture entry records whether it is a texture and the last registry generation it examined. Successful register/unregister mutations advance an atomic generation under the existing registry mutex. A repeated texture skips the registry lock/parent-view walk only while that generation is unchanged. Both positive and negative cached searches become invalid after mutation. A miss takes the registry mutex, snapshots the generation and walks `parentTexture` as before; a discovered drawable is retained by that submission. Generation saturation disables the skip rather than wrapping into a stale match. Identity metadata is cleared before retained references are dropped. The counter accessor records successful unique objects/resources and actual registry traversals; it is not a timing or GPU statistic.

**Retired upload-slab reuse.** Each primary ResourcePack may retain at most eight existing 64KiB shared upload slabs (512KiB). A fresh recording uses its pack's slabs in order, with the existing 256-byte slice alignment and immutable-within-submission rule. Further slabs and oversized dedicated uploads remain transient. A pack can return to the idle pool only after actual terminal GPU retirement, or cancellation of an ended unsubmitted command buffer. Recording cancellation destroys its open pack. The existing global 64MiB idle limit now also counts each cached slab's reported `allocatedSize`. Pool exhaustion still allocates rather than waiting for in-flight storage. Old submission wrappers detach their pack before reuse; errors retain the prior conservative poisoned-queue behavior.

The lifetime contract is precise: **retaining an MTLBuffer does not preserve a pooled slice's bytes after GPU retirement.** A `recordingToken()` weak control-block identity and `matchesRecordingToken()` were added for the parallel argument-table cache. The CPU agent invalidates/reuploads cached bytes on a token change, even if contents compare equal. A weak token prevents state-address ABA without keeping the batch or its retained tables alive and creating an ownership cycle. No cross-submission immutable-data cache is claimed. Cached hits still call `addResource`, which checks phase and ensures residency.

**Narrow completion-marker omission.** `MVKQueueCommandBufferSubmission::commitActiveMetal4Submission()` omits the extra all-queue-stage barrier plus 4-byte fill only if that Vulkan submission has **no fence, no wait semaphores and no signal semaphores**. Metal commit feedback covers its own command workload and its associated resource/query completion callbacks. Native `waitIdle` tracks every pending batch, so it does not rely on a later empty buffer as a substitute for prior-batch completion. Error and completed handlers remain installed, and `finish()` still follows resource retirement.

An otherwise empty fence submission and every semaphore submission retain the previous marker. In particular, an empty Metal commit is not assumed to prove consumption of a queued event wait. Presentation remains conservative. This reasoning uses the installed SDK27 `MTL4CommitFeedback.h:19–39`, which describes feedback after workload completion; it does not broaden that promise into completion of all queue operations.

**Optional proof counters.** Pool stats now count successful small upload-slab creations and reuses. The existing explicitly enabled encoding stats also gained `computePasses`, `computeBarrierContinuations`, `independentCopyRegions`, and `clearHelperRestores` at the GPU agent's request; that agent owns the increment sites. Ordinary execution does not enable the per-submission stats line. These are counts, not frame times or GPU measurements.

## Deliberately held

- Signal/presentation tail buffer scheduling, feedback, signal-value waits, queue-owned event references and presentation leases are unchanged. A previously satisfied or higher event value is not proof that this queue's own signal operation has retired. No broader queue-operation lifetime proof was introduced.
- Fence, wait/signal semaphore and presentation markers are unchanged. CPU emulated waits and device-loss publication remain unchanged.
- The batch recording mutex remains. This work removes redundant work inside it; it does not claim to remove contention or prove that contention existed.
- Descriptor payload traversal/live-resource validation is still owned by the state layer. This patch does not replace that required lifetime acquisition with a stale-pointer cache or attach the legacy global residency set to native queues.
- Residency sets are still cleared when packs retire, and resources are registered anew for a new submission. Persistent arbitrary resource membership needs a different ownership/eviction design.
- No reusable commit-options callbacks, cross-submission table ownership, or large scratch-buffer pool was added. Upload arenas do not authorize index-content caching or reuse of GPU output.

## Focused validation prepared, not run by this agent

New fixture: [metal4-submission-reuse.mm](../tools/tests/metal4-submission-reuse.mm). Root can compile it directly with the production Submission.mm, using the same macOS27/arm64/C++17/blocks/manual-retain configuration and Foundation/Metal frameworks as the foundation runner. Root extended its existing native-check runner to accept this fixture with ASan/UBSan; no separate test executable was launched here.

| Case | Observable contract |
|---|---|
| Duplicate resource + drawable generation | 1,000 repeated references retain/register each resource once; retaining a buffer first does not omit residency; a texture view's negative/positive registry cache invalidates on register/unregister/replacement; both drawable snapshots survive registry removal until cancellation. Fake drawables are never submitted/presented. |
| Ten-slab GPU upload/readback, three submissions | First eight slab identities reuse after completion, excess two remain transient; expected creation/reuse totals are 14/16; each generation's first/last payload bytes match GPU readback; an old completed wrapper cannot detach the new owner's pack. |
| In-flight gate + cancellation | A blocked submitted slab stays immutable after timeout; a different ended canceled pack may reuse, and an open canceled pack is destroyed; after host signal the GPU reads the original blocked bytes. |
| Native own-work and empty commit | Two independent writes with an intervening empty commit all retire, and queue idle covers both outputs without extra completion fills. |

Root separately added the Vulkan-level `unfencedSubmissionRetirement` case: unfenced/no-semaphore nonempty work and an empty submit, followed by a fence-only submission and readback **before** queue idle; then the analogous queue-idle case. This is needed because the standalone native fixture alone cannot exercise the Vulkan marker predicate. Existing semaphore generations, blocked waits, callbacks/errors, presentation and foundation tests remain relevant regression coverage for unchanged obligations.

Parallel review before freeze found no new concrete blocker in the CPU agent's token-based byte cache/slot caches or the GPU agent's compute-active barrier continuation. That bounded source review is not a test pass. All component/game results must be taken from root's new combined receipts, not inherited from r28.

## Frozen input identity

| File | SHA256 at subtask freeze |
|---|---|
| MVKMetal4Submission.h | `d6c9532af8264b6d129b9d33e10b5c0b94159a508beb515b4b3bfeedb85e9317` |
| MVKMetal4Submission.mm | `bc8e50772f46dd027b38b1e415dade40441035bf3c44708e3f7d13ec9eed0c54` |
| MVKQueue.mm | `4d8853fdef23f18f6538854ce3aefaf9c32992925fbada4e8da7d159386dc73e` |
| MVKQueue.h, unchanged | `55a5878258bf6e1531586f91214cbe777486e08a920adad7a6edea4e9dbb0bd8` |
| New submission fixture | `cb3793745adbd3680e95991f42c5de079212199e3449da43e0a2eb454492586d` |

The expected count in a fixture is an assertion awaiting execution, not an observed result. Performance and promotion remain pending the combined validation; no part of this report lowers the graphics or hidden-execution contract.
