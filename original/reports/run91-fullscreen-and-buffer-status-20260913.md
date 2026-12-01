# Run91: Run65 display restoration and original buffer-validation status

Date: 2026-09-13 (America/Los_Angeles)

## Authorization and scope

The user explicitly approved modifying, rebuilding and replacing the Run91
candidate engine after reaffirming the Run65 resolution contract. This does not
promote the ordinary BAR.app, replace public multiplayer engines, or authorize
new game/GPU tests in this deployment.

## Display restoration

The retained Run65 implementation and the Run91 source differ at the native
fullscreen transition, safe viewport selection, top-band clear, and mouse warp.
The current candidate still set SDL fullscreen to zero and replaced the selected
resolution with the safe window size. This was a regression, not a new display
policy request.

This narrow restoration changes only the Run91 GlobalRendering.cpp and
MouseHandler.cpp presentation/input boundary:

- Select a native fullscreen mode matching either the full mode or its safe
  viewport height; use SDL3's native fullscreen-mode API.
- Do not constrain the fullscreen container to a windowed usable rectangle.
- Keep the known 1512x982 display's game viewport at 1512x950 logical pixels.
  Preserve actual-display detection and the existing proportional inset policy.
- Clear the unused top band to opaque black and restore draw-FBO, color and
  scissor state.
- Keep mouse motion/button coordinates inside the safe local viewport and add
  its top offset to mouse warps, retaining the newer cursor-rebind behavior.
- Keep logical 1x drawable, CUS, NoGS, shared graphics libraries, current
  preferences and official game content unchanged.

The public/older retained engines are not replaced. The Run65 display policy
remains shared; this brings the newer candidate back to that policy.

The official test-31251 Options code was read, not executed. Resolution calls
WG.screenMode.SetScreenMode; MSAA is explicitly restart-required; supersampling
uses the existing live MinSampleShadingRate toggle. Both packaged lane delegates
preserve Off/2x/4x choices and do not disable those controls. No fake live-MSAA
claim or forced preference reset is introduced.

## Reproducibility and deployment boundary

- Engine patch: artifacts/runtime/run91-recoil-master-20260910/patches/run65-native-fullscreen-safe-viewport.patch
- Source preparation appends that patch after the existing port/buffer/primitive patches.
- Existing source-lock dependency pins are retained.
- Deployment: tools/deploy-run91-fullscreen-restoration.mjs --approved-rebuild
- Source backup: backups/source/run91-fullscreen-20260914T042208Z
- Final build/sign result: artifacts/runtime/run91-recoil-master-20260910/fullscreen-restoration-latest.json
- Per-attempt logs/outcome and app/engine backups are emitted by the deployment tool.

Source preparation and successful compilation/installation are not visual
acceptance. No tests, signature verification, post-write inspection, game launch,
GPU probe, observer or readback are performed here. Existing gameplay is not
terminated or restarted. The replacement applies on the next engine launch.

## Original VBO/VAO and actual-stack objective

The original objective is PARTIALLY COMPLETE, not overall validated.

| Area | Recorded evidence | Limit |
| --- | --- | --- |
| Instance data | Run74 56 CPU cases; Run75 10 delegate-isolation cases; local corrections delivered to 27 consumers per lane | Defined CPU scopes, not every GPU consumer |
| VAO cache | Run74 38 CPU cases; Run85 deployed VAO reuse, draw-offset bounds, allocation-size checks and EBO binding restoration to both retained engines | Not a latest-stack full game-matrix pass |
| Real translation-stack buffers | Run75 96 direct EGL/Zink/MoltenVK cases, at 0x/4x MSAA and both SS states | Historical component stack; not latest Recoil LuaVAO/NoGS execution |
| Runtime packaging | Run87 closure work, Run90 pinned development intake and source audit, Run91 app-local native payload and shared runtime | Construction/inspection evidence is not fresh live mapping or clean-machine acceptance |
| Real BAR acceptance | Earlier address fault preserved; recent user reports no colored contamination | Cause unproven; latest engine/wrapper matrix, repeated/long-game acceptance remain open |
| Other backlog | Run73 simulation desync remains separate; transient blur and ground decal presentation remain tracked | Not resolved by this fullscreen patch |

The first Run75 in-game matrix failed during preparation: zero matrix cases
passed. Later diagnostic controls do not convert that into a passed full matrix.
The Run85 engine fixes and newer stack are meaningful progress but must not be
described as completion of the original acceptance gate. No old pass count is
relabelled as current-stack validation.

References:
- reports/run74-next-session-handoff-20260908.md
- reports/run75-buffer-delivery-gpu-fault-handoff-20260908.md
- reports/run85-buffer-fixes-deployed-20260909.md
- reports/run90-devel-stack-code-audit-20260910.md
- reports/run91-native-ai-candidate-app-20260910.md
- reports/run65-native-fullscreen-safe-viewport-20260826.md
