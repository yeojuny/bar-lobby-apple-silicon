# Run94 bounded-VBO candidate: background Shore to Shore attempt

## Result

**Failed before a usable scene; not a gameplay or visual acceptance pass.**

The user authorized a background attempt, using Shore to Shore and slow human-style UI steps, while they worked elsewhere. The candidate was packaged and launched without rebuilding or replacing the engine. The UI displayed `Shore_to_Shore_V3`; one real engine process was launched. Zoom-out and actual visual inspection could not be completed.

The strongest new evidence is a zero-sized logical window and viewport during Sidecar fullscreen setup, followed by texture-size, NaN, and water-shader errors. This is a demonstrated failure in this attempt, not proof that every earlier Run94 freeze has the same cause.

## Scope and identity

- Parent: `artifacts/runtime/run94-vbo-capacity-20260919/BAR-run94-official-buildsquare-candidate.app`.
- Isolated clone: `artifacts/runtime/run94-buildsquare-bounded-recovery-20260920/BAR-run94-bounded-vbo-candidate.app`.
- Changes: the CPU-tested unsynced BuildSquare allocation adapter in both overlay lanes, the two lane manifests, and the outer resource signature.
- No engine/runtime replacement, ASAR change, protected Run91 modification, root BAR.app retargeting, or candidate promotion.
- No HOME override, Keychain action, login reset, foreground-raise command, custom grid, headless launch, injected game commands, or newly armed diagnostic one-shots.
- Engine reports `2026.09.10-0-g694e9df7 run91-macos`; the parent remains the Run94 binary, whose general 32 MiB guard was not reverted.
- Selected content: `Beyond All Reason test-31357-b06bb1a`.
- The normal launcher uses shared `BAR-Run91` state and applies its usual settings handling. This was not a fully isolated user-data experiment. No settings were manually rewritten by the task.

## UI path and limitation

The candidate was opened through the native background-app control. The initial setup overlay showed loading/downloading activity. `Play Offline` was selected. A map-selector action while the overlay was still present produced no immediate UI change. A later fresh tree showed the requested map and `Game is starting...`; the launch log then confirmed a real engine process. Do not represent this transition as a fully controlled, repeatable sequence of individually confirmed UI activations.

The control tool could not bind the independent game process by its observed name `spring` (`Invalid app`). A subsequent parent state/screenshot request timed out. No unsupported process-targeted input injection or forced foreground activation was used to work around this limit. The task therefore has no verified game screenshot, camera position, FPS assessment, or zoom-out result.

Background launch does not itself prove that every child-window transition preserves desktop focus; this was not independently established.

## Time-ordered findings

| Engine elapsed time | Evidence | Interpretation |
| --- | --- | --- |
| 0.326 s | Window initially reports 1324x963 on `Sidecar Display (AirPlay)` | An initially nonzero size existed |
| 30.396 s | Main-thread watchdog warning | Startup delay; not yet a BuildSquare allocation failure |
| 40.519 s | `SetWindowAttributes`: `logicalWindow=0x0 drawable=0x0 sdlScale=inf` | Invalid geometry is present before EGL/MoltenVK initialization completes |
| 40.924 s | Drawable becomes 1324x994, but logical window remains 0x0 | A nonzero Metal drawable does not repair the engine's logical viewport |
| 42.406 s | Loading-screen texture creation rejects zero size | The invalid size already affects presentation before LuaUI BuildSquare loads |
| 50.812 s | `Loading widget from user: BuildSquare GL4` | Adapter load is observed; this alone is not visual acceptance or full allocation validation |
| About 49-55 s | Clouds, distortion, screen copy, sensors, pause screen, SSAO and HUD report zero texture sizes or NaN values | Multiple presentation consumers receive invalid dimensions; do not disable them individually as a workaround |
| 52-55 s | Existing startup log reports `viewport=0,0,0,0` and `view=0x0@0,0` | Zero size persists into rendering callbacks |
| 55.131 s | Water shader compilation fails after generated `inf` expressions | Consistent with the invalid-size cascade; exact source-level cause still needs inspection |
| 81.928, 112.216, 142.524 s | Repeated watchdog warnings, frame remains pregame | The attempt did not reach a usable match |

Inference: invalid window/view dimensions are the earliest concrete rendering failure in this attempt and explain the immediate zero-size/NaN errors. Whether background launch, Sidecar transitions, a specific SDL change, or another window-lifecycle issue produces those invalid dimensions still requires a bounded source investigation/comparison. Do not claim that the background condition alone is proven causal.

## Separate graphics-stack warning

The startup stream also contains:

```text
[MVK-BUILD-ERROR] Cereal serialization Archive for MVK_spirv_cross::CompilerMSL::Options is not completely defined. Missing 4 bytes.
```

The message reports a 160-byte struct, 7 expected padding bytes and a 149-byte archive. This is actionable evidence for the retained MoltenVK/SPIRV-Cross integration audit, but no direct causal link to the zero window size or historical freezes was established here. Do not silently update a dependency, drop a retained patch, or clear caches to hide the warning.

Fontconfig also reported `out of memory`; that wording is not proof of exhaustion of system RAM or GPU memory. The earlier `spring-headless ENOENT` checksum warning is retained in the launch evidence and is not newly attributed as the freeze cause.

## Cleanup and acceptance boundary

The task requested SIGTERM for its own engine after checking the parent PID and executable identity. It then stopped its own launcher. The engine did not complete graceful termination promptly, so its executable path was confirmed and SIGKILL was sent only to that test process. Final process disappearance is recorded in `background-shore-test/outcome.json`.

The original CPU result remains 22 passing checks. This runtime attempt neither proves that the bounded allocation fixes the freeze nor proves that it caused this failure. The pre-LuaUI zero-size error must be addressed independently. The protected Run91 baseline remains designated; this candidate is not accepted.

## Evidence and next bounded work

Evidence directory: `artifacts/runtime/run94-buildsquare-bounded-recovery-20260920/background-shore-test/`.

- `preparation.json`: packaging scope and identities.
- `lobby-log-initial.txt`, `lobby-log-followup.txt`, `lobby-log-engine-followup.txt`: successive, non-overlapping portions read from the live launch log.
- `engine-infolog-before-stop.txt`: engine-owned log snapshot taken before termination.
- `process-snapshot.txt`, `engine-stop-request.json`, `cleanup.json`, `outcome.json`: process and cleanup evidence, selected source line numbers, and acceptance limits.

Next investigation should trace nonzero window dimensions through fullscreen transitions, `ReadWindowPosAndSize`, and the Cocoa/SDL-to-EGL boundary, and separately identify the missing compiler-options serialization field. Keep visual consumers and synced content unchanged. Engine rebuilding/replacement and a new foreground or alternate-display acceptance run remain separate decisions; do not repeat this broken background run while the user is working.
