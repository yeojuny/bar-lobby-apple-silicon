# Run65 UI Color-Block Contamination: Clean Handoff

Date: 2026-08-27

## Objective

Diagnose the progressive magenta, cyan, and yellow rectangular-block
contamination seen in unrelated UI surfaces and, at times, inside PIP/minimap
rendering. Start read-only. Do not patch around individual symptoms before the
shared owner is proven.

## Protected State

- Active app: `sources/bar-lobby/dist/mac-arm64/BAR.app`
- Active generation: Run65 plus the black-notch follow-up
- Immutable recovery point: Run54
- Do not rebuild or replace either Recoil engine.
- Do not update or replace Mesa/Zink, Vulkan Loader, Vulkan Headers, MoltenVK,
  SDL3, SPIRV-Cross, or SPIRV-Tools during this investigation.
- Do not change synced content or simulation behavior.
- Preserve the same shared translation-runtime behavior for bar-lobby and
  bar-chobby.
- Do not use `the retired BarOnMVK workspace` as evidence or source of truth.

## Confirmed Observations

- The blocks are not exclusively magenta. Cyan and yellow blocks also occur.
- Contamination can accumulate over time rather than appearing as one fixed
  bad frame.
- It affects UI that is unrelated to PIP, including the lower-right player and
  resource display area.
- PIP/minimap can also receive foreign grids, text, or colored blocks,
  especially around zoom or resource recreation.
- The symptom existed occasionally before the newest Radar Preview changes and
  became more severe recently.
- Supersampling changes visual sharpness and may provoke resource recreation,
  but the contamination existed before supersampling was enabled.
- Disabling `Reclaim Field Highlight` removed that widget's own yellow field,
  while changing maps later made that effect normal. It is not sufficient to
  explain the shared UI contamination.
- The current official Radar Preview intentionally uses a tiled/cube-style
  coverage visualization. That intended pattern must not be conflated with
  foreign pixels persisting in unrelated surfaces.
- No corrective source, engine, stack, or app change was made during the final
  diagnosis in the previous task.

## Do Not Promote These Into Root-Cause Claims

- `Radar Preview is the root cause`: rejected as a working assumption because
  the general contamination predates it.
- `PIP is the root cause`: rejected because ordinary UI is also affected.
- `Supersampling is the root cause`: rejected; it may be a trigger or amplifier.
- `Settings/Quit is the root cause`: unproven; those actions may only expose a
  pre-existing state or resource-lifetime defect.
- `Reclaim Field Highlight is the shared root cause`: rejected.
- `The problem is one hard-coded magenta color`: rejected by cyan and yellow
  manifestations.
- `The 2877x2877 DrawGenesis viewport belongs to classic radar/sonar`: rejected;
  their known stencil targets are approximately quarter-view size.

## Still-Plausible Owner Classes

These are classifications to test, not conclusions:

1. Shared GL state escaping a widget or render call-in: shader, texture unit,
   sampler, VAO/VBO/IBO/SSBO, blend equation, color mask, stencil, depth mask,
   scissor, viewport, or active framebuffer.
2. R2T/FBO texture lifetime or reuse: stale attachment, incomplete clear,
   resized texture reuse, wrong dimensions, or a destroyed/recreated resource
   still referenced by a display list or cached draw path.
3. Texture/vertex data interpreted through the wrong format or binding. The
   varying magenta/cyan/yellow channels are compatible with this class.
4. Display-list or UI cache retaining a stale texture/buffer reference.
5. Zink/MoltenVK synchronization or resource-aliasing behavior exposed by
   frequent offscreen resource recreation. This requires evidence before any
   translation-stack change.

## Trigger Versus Owner Rule

Radar Preview, PIP zoom, minimap mode changes, Supersampling toggles,
Settings/Quit dialogs, and widget reloads may be useful reproducible triggers.
Treat them as triggers or transport paths unless an isolation test proves one
owns the first bad state. A surface displaying contamination is not necessarily
the surface that created it.

## Authoritative Evidence

- Screenshots and bounded live-log snapshots:
  `reports/run65-live-display-list-contamination-20260827/`
- Current project status and active-lane declaration:
  `reports/hq-status.md`
- Mandatory graphics contract:
  `GL4-CAPABILITY-CONTRACT.md`
- Run65 fullscreen/safe-viewport record:
  `reports/run65-native-fullscreen-safe-viewport-20260826.md`
- Active editable LuaUI inputs:
  `sources/bar-lobby/bundled-assets/macos-luaui-overlays/`

Archived runs, backups, generated app copies, and reference clones are evidence
only. They are not active edit targets. Do not search every copy together; lock
each comparison to a named generation and exact path.

## Safe Investigation Order

1. Build a timestamped symptom chronology from existing screenshots, reports,
   manifests, and logs. Identify the earliest known block and the first clearly
   worsening run.
2. Compare only the narrow unsynced/render changes between the last clean or
   low-frequency generation and the first worsening generation.
3. Separate producers from victims by recording the first bad GL/resource
   state before the first visible block, not after contamination has spread.
4. If runtime observation is later authorized, begin with one clean app launch
   and a bounded trigger sequence. Do not persist option changes or modify
   content.
5. If instrumentation becomes necessary, make it observation-only and narrowly
   scoped around call-in boundaries. Record state without resetting it first.
6. Propose a minimal owner-boundary correction only after one isolation result
   reliably stops the first contamination event.

## Stop Conditions

Stop and report before any action that would:

- rebuild or replace an engine;
- alter the translation stack;
- edit synced LuaRules/content;
- broadly reset GL state after every widget;
- disable CUS GL4 or established NoGS feature families;
- delete, move, or consolidate historical evidence;
- modify the active app merely to test a speculative theory.

