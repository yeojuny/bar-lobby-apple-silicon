# Scav completed-animation hash reconstruction

Date: 2026-09-29. User-selected model/effort: GPT-6.1 Sol / max.

**Result:** all 1,114 native READY cached checksums reproduce from 6,249
reconstructed ordered inputs, including all 177 previously excluded scripts
(2,147 inputs). ARM64 and macOS x86_64/Rosetta CPU runs both exit 0 with zero
mismatches. First failed reconstruction: none.

The 590 absent records are 540 ATurn and 50 AMove. They are explicitly marked
**inferred**, not captured. Their reconstruction is source-supported for named
fields and conditional on preserving the observed padding bytes.

## Exact source reasoning

Source root: `artifacts/runtime/run94-chobby-official-20260704-20260924/source`.

- `rts/Sim/Units/Scripts/UnitScript.cpp:301`: TickMoveAnim modifies a local position and the LocalModelPiece. MoveToward receives dest and speed by value (line 117); it does not write AnimInfo.
- `UnitScript.cpp:311`: TickTurnAnim modifies a local rotation and the LocalModelPiece. TurnToward receives dest and speed by value (line 138); it does not write AnimInfo.
- `rts/Rendering/Models/LocalModelPiece.hpp:67` and `LocalModelPiece.cpp:90`: setters write piece position/rotation and dirty state, not the animation record.
- `UnitScript.cpp:219`: TickAllAnims updates ai.done, conditionally copies waiting completions to doneAnims, and hashes ai at line 225. ATurn/AMove do not change type, axis, piece, speed, dest, accel or hasWaiting.
- `UnitScript.cpp:204`: hash iteration is sorted by (piece, animType, axis). The captures contain no duplicate keys; duplicate/coverage guards reject ambiguous reconstruction.
- `UnitScript.cpp:228`: completed records are erased only AFTER every record has been hashed. Absence from READY live/done therefore implies a completed nonwaiting record under this capture phase. All 590 missing PRE records have done=0 and hasWaiting=0.
- `rts/System/ContainerUtil.h:53`: erasure copies the last record into the removed slot, pops the back, and revisits that slot. This changes the READY live order, not the earlier per-script hash order.

There is no per-script swap/pop before hashing. The reconstruction uses sorted
PRE identities with their post-tick bytes for hashing, then separately simulates
the source's post-hash erasure. It does not fold the observed READY live order
and does not model the serial script aggregate or AnimFinished callbacks.

## Construction and actual checks

For each PRE key, use its actual READY live/done record if present. Otherwise
require ATurn/AMove and nonwaiting flags, preserve the PRE raw bytes and replace
byte 24 (done) with 01. Reject any unsupported missing type, duplicate key,
extra/missing unit, observed padding change or named-field contradiction.

| Evidence | Result |
| --- | --- |
| Actual READY records used | 5,619 live + 40 waiting done = 5,659 |
| Inferred completed nonwaiting records | 590, all ATurn/AMove |
| Total reconstructed hash inputs | 6,249 |
| Correct PRE cached seed retained | All 1,114 scripts |
| READY done sequence after sorted completion copies | Exact raw-byte/order match for all 1,114 |
| READY live sequence after 630 swap/pop removals | Exact raw-byte/order match for all 1,114 |
| Actual native READY cached checksums | 1,114/1,114 match on both CPU architectures |
| Newly covered scripts | 177/177 match; zero failures |

The existing tiny CPU fixture from the preceding audit was reused with the new
case file and official SpringHash/xxhash headers. No new engine build occurred.
Its historical output field name native_retained_cases now covers the supplied
full reconstructed case set; it does not mean all records survived.

## Assumptions and evidence limit

The source proves unchanged named fields for these missing ATurn/AMove records.
It does not universally guarantee the two implicit padding bytes through C++
typed sorting/copying/stores. Every observed native padding byte is zero;
the inferred records preserve PRE's zero padding. Native true is represented
as 01 in the captured waiting-done records and the audited CPU layout.

Thus the full inferred raw28 stream is a conditional reconstruction, not a
capture of the erased bytes at the hash call. Agreement with the actual 32-bit
cached checksums is strong reproducibility evidence under these conditions,
not direct observation of each byte or a mathematical exclusion of collisions.

This closes the omitted-record ambiguity for the native checksum reproduction.
It does not prove a Windows transition, hash defect or the incident cause.
Parent retains collector/driver ownership and the actual Windows comparison.

Evidence directory: `artifacts/validation/scav-multiplayer-sync-20260929/completed-hash-reconstruction-1790744988271/`. Key files are
reconstructed-inputs-NOT-CAPTURE.json (per-unit/key provenance and erase visits),
all-script-hash-cases.tsv, additional-177-hash-cases.tsv, reconstruction-summary.json,
arm64-hash-result.json and x86_64-hash-result.json. The helper is
reconstruct-native-completed.mjs.

No Wine/replay, collector/driver change, product/content/source edit, engine
build or callback/floor/fmod audit occurred in this task.

