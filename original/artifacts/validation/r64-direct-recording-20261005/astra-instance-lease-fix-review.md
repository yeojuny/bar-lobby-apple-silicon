# Astra final source review: native parent lease and Instance callback cutoff

2026-10-05. Reviewed actual `MVKInstance.h/.mm` and `MVKQueue.h/.mm` against `backups/runtime/r64-native-owner-20261005/`. Read-only review; no source edits, build, CPU test execution, GPU/game run or additional agents. Build and regression-test results are separate root-owned evidence.

**Result: no remaining concrete source blocker identified in the corrected v2 four-file patch within this review's parent-lifetime/callback-cutoff scope.** An initial compile blocker was reported and corrected by root during review. This conclusion does not certify unrelated callback owners or replace the targeted teardown/concurrency tests.

## Corrected finding

The first patch accidentally inserted `class MVKNativeQueueLifetime;` inside `MVKQueue`'s protected section as well as at namespace scope. This introduced a separate incomplete nested type, shadowing the implemented global helper in `MVKQueue::signalMetal4Semaphore()` and preventing its `make_shared` from compiling. Root reported the v1 build failure, then removed that nested declaration. Current `MVKQueue.h` has only the global declaration at line 36; the shadowing defect is resolved. This reviewer did not perform the build.

## Callback cutoff and refcount dispatch

- `MVKInstance::destroy()` (`MVKInstance.mm:850`) takes `_dcbLock`, sets `_publiclyDestroyed`, clears both fast callback-presence flags, and **unlocks before releasing the public reference**. This serializes the cutoff with every callback already executing under that same lock.
- Both terminal dispatch paths (`MVKInstance.mm:157` and `:200`) check `_publiclyDestroyed` after acquiring `_dcbLock`. A worker that observed an old fast flag before destruction cannot invoke an application callback after passing through the lock: it observes the cutoff and returns. An already-running callback finishes before public destruction can pass the lock. The earlier flag-only check/use race is closed.
- `_publiclyDestroyed` need not be atomic in this implementation: its actual reads and write are all under `_dcbLock`, apart from pre-publication initialization. The fast `_hasDebugReportCallbacks` and `_hasDebugUtilsMessengers` fields are now initialized atomics; the prior unlocked presence-read/callback-destruction data race is removed. The common reporting wrapper may do redundant work if it sampled an old presence value, but the terminal gate still prevents callback delivery.
- The delayed Instance destructor still changes `_useCreationCallbacks` and emits `MVKLogInfo`. Its presence flags remain false and terminal dispatch remains suppressed, so the destructor cannot invoke a creation-chain callback after `vkDestroyInstance` returns. Ordinary stderr logging continues. This respects the previously cited creation-chain callback lifetime; it intentionally omits optional destruction debug messages at the public boundary.
- `MVKVulkanAPIObject::destroy()` is a **qualified** call into its inherited `MVKReferenceCountingMixin<MVKBaseObject>::destroy()`. It calls `release()`, whose last-reference branch calls qualified `MVKBaseObject::destroy()` and deletes the object through its virtual destructor. There is no virtual redispatch back into `MVKInstance::destroy()`, so neither recursion nor repeated public-reference release is introduced. Ordinary no-extra-retain instance destruction follows the same final destructor with the callback lock already unlocked.

Calls to create/destroy child callbacks after public instance destruction remain invalid application use. The patch need not make an invalid double `vkDestroyInstance` idempotent. Callback reentrancy limitations and legal child-destruction prerequisites remain those recorded in `astra-instance-lease-review.md`.

## Native lease and host tail

- `MVKNativeQueueLifetime` (`MVKQueue.mm:33`) retains Instance → Device → Queue and releases Queue → Device → Instance. Instance therefore outlives the entire Device destructor, which still reads PhysicalDevice and tears down queues. Queue release occurs while its Device is retained.
- `_nativeLifetime` is the first data member in `MVKQueueSubmission` (`MVKQueue.h:254`). Reverse member teardown destroys wait semaphores and all derived submission members before releasing this lease. The existing `_queue->release()` in the submission destructor body is safe because the lease still independently owns Queue and Device. Remaining base destructors are empty/default and do not dereference the released raw device.
- Both submission constructors acquire this lease only for native Metal4. Legacy submissions keep a null lease. The helper is not installed as a permanent member of Queue or Device, so Device's ownership of Queue does not become a permanent reverse-reference cycle.
- `MVKQueue::submit()` copies the lease before dispatch. Its block independently captures the shared lease and creates `hostLifetime` before executing the submission. `execLock` is constructed later, so its destructor unlocks the job-count mutex before `hostLifetime` is released. The block capture can extend ownership still further. Immediate native completion can destroy the submission without deleting the Queue/Device while this host tail still uses them. The synchronous branch is protected by the local lease until function return.
- The device-error early return now stores `deviceResult` before potentially destroying the submission, and returns that stored value. It no longer dereferences `_device` after destruction could have released the last owner.
- `waitIdle()` now drains live host jobs even after native device loss, while retaining the existing native failure return before GPU-idle waiting. This is the appropriate distinction between CPU replay completion and missing GPU success; the change is not a proof that every conceivable host job makes bounded progress.
- `signalMetal4Semaphore()` adds the same parent lease to both error and completion callbacks. This covers the standalone native acquire-signaling path, which has no `MVKQueueSubmission`. Failed registration/end/submit paths release the local batch and captured lease; submitted work retains them through its semantic callback ownership. Error-handler capture may survive until batch destruction after successful completion, which is conservative retention rather than premature release.

The patch does not attach these leases to reusable pools or `failedEvents`. Existing notification ownership is detached at semantic completion/poison, and callback captures are eventually destroyed with the completed batch. Native feedback that never arrives can still extend retention; this patch does not invent a timeout-based unsafe release or prove every failure's liveness. The initial lease is acquired while its entry/submission parents are valid; callers may not race new public use with public destruction.

## Reviewed v2 identity

Files are under `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/`:

| File | SHA-256 |
| --- | --- |
| `MVKInstance.h` | `fca15adf11b560b3c0671fd1defac772416f617834dceaf17657e63f3dab07ac` |
| `MVKInstance.mm` | `1125b1cd52f72b83ad5618b5e8b064fc38ebd3e3101dec7ce5148575dfe78945` |
| `MVKQueue.h` | `42b01307e6e337b439f445d9f2fb4c1752688938ed2f0b98cd4cec6057b33660` |
| `MVKQueue.mm` | `d4d4e2835f2a39f3c8c9f2098d8771c2822455e1445f2fdb8f96e83dab6c65d2` |

Exact official pre-change Instance/refcount comparison and Vulkan callback-lifetime references are in `astra-instance-lease-review.md`. This final review applies to the hashes above, including removal of the initial nested declaration. It grants no app promotion or engine/runtime acceptance by itself.
