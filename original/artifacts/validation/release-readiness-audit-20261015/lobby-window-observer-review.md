# Independent Lobby fullscreen observation review

The proposed observation correction is source-backed and does not require a launcher, engine or environment change. Visual acceptance is still pending.

The retained SDL Cocoa implementation says a style change clears the title (lines3082–3084), sets fullscreen to `kCGMainMenuWindowLevel + 1` when topmost is allowed (3092–3094), and orders the fullscreen window front (3101–3104). Recoil's actual macOS SDL3 path restores and sizes the window, requests fullscreen and logs its resulting geometry (`GlobalRendering.cpp`1460–1474). A capture selector restricted to layer0 and a nonempty title can therefore exclude the actual fullscreen game window.

The current launcher restores `Fullscreen=1` on macOS (`springsettings.ts`141–143), so the attempt3 fixture's appended0 did not produce a windowed comparison. Ordinary game launch hides the Electron BrowserWindow only (`main-window.ts`139–141); the `app.hide()` policy belongs to the detached Chobby path. No source evidence currently calls for changing either behavior.

Use the same existing one-shot capture across all layers, restricted to the exact owned native PID. Require a unique onscreen window matching the current native log's logical dimensions, then capture that exact window ID and inspect its pixels. Drop only the invalid layer/title assumptions. Do not capture the500x500 auxiliary, infer pixels from completed frames, switch Spaces or change fullscreen policy as an unproved workaround.

Attempt2 retains380 progressed frames, native exit0/PID absence and Lobby-return evidence; its black auxiliary capture is not evidence of a black game or a successful visual check. Attempt3 remains observer-failed. The source explains the selection defect; actual corrected fullscreen capture is still required. Preserve all earlier records and existing guard, timeout, loading/progress and normal-return requirements. No new tool, probe, benchmark or source change is recommended.
