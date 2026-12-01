# StartBuilding SIGNAL 1: initialization and inheritance

2026-09-29. Bounded source audit in `artifacts/runtime/run94-chobby-official-20260704-20260924/source`. No execution or modifications outside this new report.

## Result

**An external engine StartBuilding call must start with signalMask=0 in the inspected source. No stale-mask inheritance through normal stack-pool or registry reuse was found. Its initial SIGNAL 1 cannot kill that newly created external-call thread.**

There are two independent protections: RealCall explicitly supplies mask0 and Start unconditionally writes it; additionally, the new external-call thread is not registered in the instance's thread list during its initial Tick. SIGNAL enumerates that registered list.

Parent-supplied content evidence, not re-read here: `legmohoconct.cob`, MD5 `6dda5586b9c037811d6dc37c3ee2a4ea`, 2223 bytes; StartBuilding index10, words291..320, executes SIGNAL 1 before TURN piece1/axis1 and WAIT_TURN, without a preceding conditional jump or SET_SIGNAL_MASK. The confirmed S3O/piece mapping is accepted as separate evidence; Windows piece1 pose remains uncaptured.

## Fresh external call: exact chain

1. CobInstance.cpp:398 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobInstance.cpp:398`) calls `COBFN_StartBuilding`. Numeric Call resolves the script index and enters RealCall at CobInstance.cpp:696 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobInstance.cpp:696`).
2. CobInstance.cpp:584 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobInstance.cpp:584`) constructs a local `CCobThread`, assigns an ID, calls `newThread.Start(functionId, 0, args, false)` at line591, then immediately calls `newThread.Tick()` at line593. Recursive external calls use the same explicit zero, not the caller's mask.
3. CobThread.cpp:147 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.cpp:147`) sets `state = Run`, the entry PC, and unconditionally `signalMask = sigMask` at line156. This is an explicit assignment, not reliance on fresh allocation being zero-filled.
4. SIGNAL invokes `cobInst->Signal(value)`; it does **not** set the current mask. SET_SIGNAL_MASK is a separate opcode: CobThread.cpp:532 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.cpp:532`).
5. CobInstance.cpp:744 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobInstance.cpp:744`) visits `threadIDs`, skips threads when `(signal & mask) == 0`, otherwise marks them Dead and queues removal. For mask0, `1 & 0 == 0`.
6. The new external-call thread is added to the registry only after its initial Tick yields: CobInstance.cpp:620 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobInstance.cpp:620`). `AddThread` performs the move and `owner->AddThreadID` at CobEngine.cpp:40 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobEngine.cpp:40`). Constructor and Start do not register it. With the supplied straight-line bytecode, its leading SIGNAL therefore cannot even select this local thread from the registered list.

SIGNAL 1 can still kill *older registered* threads whose masks include bit1. That can affect later script activity, but is not self-cancellation of this fresh startup before TURN.

## Constructor, reset, and reuse

- `signalMask` has an in-class initializer of zero: CobThread.h:158 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.h:158`). Both the normal constructor and the empty creg default constructor receive member initialization.
- The explicit reuse mechanism moves **dataStack and callStack vectors**, not a previous thread's scalar fields: CobThread.cpp:55 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.cpp:55`). Destructor lines79..89 clear those vectors before returning them to their free lists. A previous mask is not stored in that stack pool. Fresh scalar state plus Start's explicit write supplies the reset; no missing pool-reset inference is warranted.
- Move and copy assignment explicitly transfer the source thread's mask at CobThread.cpp:100 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.cpp:100`) and CobThread.cpp:127 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.cpp:127`). Registry insertion uses this assignment, so reused destination storage does not retain its old mask. Moving a yielded external startup preserves its zero.

## Real inheritance path, distinct from an engine call

The COB **START / start-script** opcode constructs a child and calls `t.Start(r1, signalMask, {{0}}, true)`: CobThread.cpp:372 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.cpp:372`). Here inheritance is intentional: a parent mask1 produces a child mask1. Queued children are registered through CobEngine.cpp:81 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobEngine.cpp:81`) before their scheduled execution.

**Conditional real path:** if content starts script index10 through START from a mask1 parent, the registered child reaches SIGNAL 1 with mask1 and can mark itself Dead. The interpreter's `while (state == Run)` then exits before TURN: CobThread.cpp:237 (project path `artifacts/runtime/run94-chobby-official-20260704-20260924/source/rts/Sim/Units/Scripts/CobThread.cpp:237`). This is a source-established conditional behavior, not evidence that legmohoconct has or executed that caller. The parent's supplied StartBuilding body alone does not establish invocation origin.

## Proof limits and stop

This rules out **normal external StartBuilding inheriting a stale mask1 and self-killing at its leading SIGNAL** in the inspected source. It does not prove that both incident runs actually invoked that external path, nor compare their PCs, registered thread IDs/masks, or earlier signaled threads. No fresh binary audit was performed for these functions. A memory defect, corruption, or source-to-binary mismatch is not inferred or claimed.

No CPU mock was run: it would merely mirror these explicit assignments and registration rules, not establish an incident path. No games, Wine, helpers, collectors, product edits, or broad tests. The six-turn simulation-desync cause remains unresolved; this narrow stale-mask hypothesis is unsupported for fresh engine calls.
