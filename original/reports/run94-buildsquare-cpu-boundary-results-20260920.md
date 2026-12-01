# Run94 BuildSquare bounded-buffer CPU results

## Outcome

The corrected CPU fixture completed all 22 scoped checks successfully under `/opt/homebrew/bin/lua5.4`: exit status 0, empty stderr. The only correction in this follow-up was restoring `local SIMPLIFIED_MINIMAP_ENABLED = true` in the extracted fixture, matching the official widget. The candidate wrapper itself was not changed.

Status: **source-only, CPU checks passed, not deployed**.

This result does not establish real GPU allocation, rendering correctness, performance, engine LuaJIT compatibility, full-widget initialization, or resolution of the reported freeze. No game was launched, no engine was rebuilt or replaced, and no active application or user setting was changed.

## What was exercised

The fixture compiles the actual wrapper and its transformed official source. It executes the extracted buffer helpers, buffer initialization/cleanup, and world/minimap draw callbacks against mock VBO/VAO objects. It does not substitute a separately reimplemented splitting algorithm. The whole official widget and its gameplay integration are not executed.

| Checks | Count | Result and limits |
| --- | --- | --- |
| Source compilation, CRLF normalization, and rejection of missing/malformed/unexpected official source | 6 | Passed in host Lua 5.4 |
| Initial allocation | 1 | Mock observes a 9 MiB world buffer, no overflow buffer, and the unchanged separate 1.125 MiB minimap buffer |
| World batch sizes 0, 1, 131071, 131072, 131073, and 262144 | 6 | Correct source ranges, destination capacity and per-pass draw counts; independent minimap draw retained |
| Empty upload, over-capacity upload, and partial-record rejection | 3 | Rejected before upload; oversized/misaligned records do not allocate overflow |
| Maximum batch -> one record -> maximum batch | 1 | Overflow resource reused; no stale overflow draw when the batch shrinks |
| Failure at VBO creation, VBO definition, VAO creation, vertex attachment, or instance attachment | 5 | No partial resource published or upload performed; allocated mock resources cleaned, retry succeeds |
| Total | 22 | Passed within the stated CPU/mock scope |

Cleanup checks assert that a referencing VAO is deleted before its VBO, that resources are not double-deleted, and that the mock fixture has no remaining allocated buffers or VAOs after cleanup. These checks cover the injected failure paths, not every possible real driver failure.

## Capacity correction and why it is bounded

The official layout remains 18 floats, or 72 bytes, per cell. The official total budget remains 262144 cells. The proposed adapter divides the original 18 MiB world allocation into two independently bounded 131072-cell buffers of 9437184 bytes each. The second is created only when more than 131072 records are needed.

This preserves capacity without reverting the corrected incoming-size checks, raising the engine guard, removing official footprint presentation, or reducing the record count. It leaves shaders, primitive type, CUS/NoGS policy, synced content, AA/SS preferences, and minimap allocation unchanged. When overflow is used, each world pass requires two draws rather than one; runtime cost remains unmeasured.

The mocked 16 MiB per-buffer guard accepts both buffers. That proves the arithmetic and tested control flow, not hardware support or a fix for the lobby freeze. The general 32 MiB guard in the existing Run94 engine was not reverted or otherwise modified.

## Evidence

- Candidate: `artifacts/runtime/run94-buildsquare-bounded-recovery-20260920/LuaUI/Widgets/gui_buildsquare_gl4.lua`.
- Executed corrected fixture: `artifacts/runtime/run94-buildsquare-bounded-recovery-20260920/cpu-audit/bounded-buffer-fixture-v2.lua`.
- Result, input hashes, all case names, stdout and stderr: `artifacts/runtime/run94-buildsquare-bounded-recovery-20260920/cpu-audit/outcome-v2.json`.
- The first incomplete attempt remains in `cpu-audit/bounded-buffer-fixture.lua` and `cpu-audit/outcome.json`.
- Change ownership and the original fixture error: `reports/run94-buildsquare-change-provenance-and-cpu-audit-20260920.md`.

## Remaining decision boundary

The scoped CPU prerequisite is complete. Installing this adapter in an isolated application and assessing actual BAR behavior is a separate integration/acceptance step. Do not retarget BAR.app, promote this candidate, replace an engine, run the game, or arm diagnostics based only on this report.

An eventual application comparison must preserve the engine/runtime/content/settings identity apart from the intended unsynced adapter, apply equivalent behavior to both supported lanes, and keep protected Run91 recoverable. Do not add custom grids or historical aesthetic layers. Do not change HOME, account state, Keychain, or login-encryption settings.

The original lobby freeze remains a separate unresolved diagnosis. In particular, a BuildSquare buffer adaptation must not be presented as the explanation for a lobby-only stall before the game process reaches that code.
