# Run94 canonical resource integration — 2026-10-01

Status: an independent candidate was assembled and signed; it is **not promoted**.

Current candidate identity after the bounded parity follow-up is recorded in
`artifacts/validation/run94-parity-backlog-20261001/candidate-update-receipt.json`.
See `reports/run94-parity-backlog-progress-20261001.md`. Earlier checkpoint
inventories and gates below are historical where explicitly superseded.
The installed root app and immediate rollback retain their reviewed inventories.
No game, GPU trial, engine build, stack replacement or publication occurred.

## Reviewable result

Candidate: `artifacts/runtime/run94-canonical-integration-20261001/BAR-canonical-resource-candidate.app`.
Assembly receipt: `artifacts/runtime/run94-canonical-integration-20261001/assembly-receipt.json`.
Reviewed assembly lock SHA256: `107fad96380c2fc6a1c0786cd8dd2383173f8e4ad9f61fae7019a6b99f40383f`.

The assembly starts from current independent `BAR.app`, including the Sept29
content-writer correction. It preserves the entire launcher ASAR, its deliberately
disabled native updater, both engine binaries, translation runtime, user settings
and official build-placement policy. Only reviewed overlay inputs and app signing
metadata change. The launcher's bytes outside its existing signature region must
remain equal. Unexpected ASAR, engine, runtime, framework or Info.plist changes
fail the assembly boundary. The final receipt records 32 changed entries, including
new helper files, directory normalization and signing metadata.

Immediate rollback remains `backups/apps/run94-content-writer-20260929/BAR.app`.
Both protected app inventories matched the pins after assembly. No historical
retired app payload is used as a build or rollback dependency.

## Changes and scope

| Change | Completed scope | Remaining evidence |
| --- | --- | --- |
| PIP observation-time history and helper | Current paired canonical source packaged; actual-source CPU checks pass | Effective VFS resolution and game/visual acceptance |
| AttackRange lifetime | Reuse VBO, VAO and shaders across option/selection refresh; clear stale instances; both lanes packaged | GPU resource and range presentation acceptance |
| UnitStencil empty mask | Clear a requested render target even after its last unit/feature disappears; both lanes packaged | GPU acceptance; existing bounding geometry remains a visual candidate |
| Decals expiry accounting | Expired decals now leave spatial area accounting as well as the VBO; both lanes packaged | GPU acceptance; broader 16-layer/version/provider-lifetime migration deferred |
| Options/InstanceVBO status and opt-in diagnostics | Paired source changes packaged; acceptance consumer requires actual satisfied statuses | Actual game dispositions and effective loaded-source identity |
| Auto-updater progress exception | Source catches a rejected progress subscriber and tests lifecycle/cancellation | Source only; packaged updater stays hard-disabled and unchanged |
| Nano/Energy GS selector contributions | Exact official preimages, patches, review notes and CPU checks prepared separately | Official coordination/publication; no synced product application |

The resource fixes address demonstrated lifetime/accounting defects. They do not
constitute a visual parity or FPS result. CUS, Healthbars, MapEdge, selective NoGS,
accepted direct UnitStats/FlowUI corrections, AA/SS and both-lane shared runtime
remain protected.

## Content and input identity

The canonical source origin is `aa9c710…`; the most recently played official
content is separately pinned to `11f7f951bb74d9a1fe621b7f32d6b010f13c8709`
(`Beyond All Reason test-31443-11f7f95`, package
`ebfd3af395ca9374093a64b4277700f7`). The candidate locks distinguish those roles.
All eight required official archive dependencies were verified by SDP/pool size,
MD5 and CRC against the fixed current package. Six match the older source-origin
content; PIP minimap module loading and InstanceVBO have changed. The retained
Run75 resize/append anchors still match. Module existence alone does not establish
which bytes the live game will load.

Current archive evidence SHA256:
`7fe4d43171c7a10849d84378acf6934f6d5b9457613d09d7cf97e16ab09f78fb`.
The immutable staged snapshot is `canonical-source-snapshot-v2` under the result
directory. An initial assembly stopped before copying the app because empty
canonical directories were counted in the source digest but omitted by staging.
The original review inputs and failure receipt are retained. V2 pins the actual
staged tree and permits only exact removal of obsolete empty directories inside
the new clone; extra files still reject assembly.

This is a migration of a pinned working app. It is not a fresh portable launcher
build with a complete source dependency lock. The release plan still records
that separate limitation. Clean-machine closure, publication signing/licensing,
portable update ownership and broader stack intake remain separate gates.

Measured after assembly, the project directory reports **23.75 GB** and this new
result directory reports **0.661 GB**, including its **0.651 GB** candidate app.
The earlier storage cleanup's 23.09 GB result is historical. This candidate was
made with APFS clone copying; these directory allocation totals do not measure
exclusive physical blocks or volume free-space consumption. No trial game cache
was cloned. The current app and immediate rollback remain the protected copies.

## Verification

Checks were run on actual source where indicated, with fixtures for packaging and
acceptance boundaries. These counts describe separate checks, not a deduplicated
aggregate:

- PIP: 20 actual-source cases, including death, ID reuse and backward seek.
- AttackRange: 50 refreshes, repopulation and exactly one final release per mock
  handle; paired Lua syntax checks.
- UnitStencil: unit-to-empty and feature-to-empty actual-source cases; paired
  syntax checks and no draw on empty instances.
- Decals: 12 actual-source cases, including the reproduced area retention leak;
  paired Lua syntax checks.
- Diagnostic/disposition signals: 79 CPU checks.
- Source updater: 21 lifecycle/policy checks and targeted TypeScript validation.
- Official archive helper: 19 CPU checks.
- Canonical intake/migration boundary: 26 checks.
- Background acceptance consumer: 20 CPU checks; launch/cleanup guards: 14 focused
  CPU checks. Neither is actual runtime acceptance.
- Official contribution drafts: 83 CPU selector cases, full-file Lua syntax and
  forward/reverse patch checks without applying them to product content.
- Final candidate: deep/strict signature verification, reviewed migration
  boundary and protected root/rollback inventory verification passed.

## Background and visual gate

The trial did not launch Lobby or Chobby. The pinned engine declares `--hidden`
but never consumes `FLAGS_hidden` or sets `SDL_WINDOW_HIDDEN` during its active
window creation. Accepting the argument cannot guarantee a hidden first window.
The new trial fails before cloning or launching rather than relying on that
unqualified assumption. It does not reuse the retired native hook. Exact evidence
and guard checks are in
`reports/run94-canonical-background-gate-preflight-20261001.md`.

Consequently actual Options/InstanceVBO dispositions, loaded PIP fingerprints,
GPU behavior, range/stencil visuals and ordinary BAR.app acceptance remain
pending. Diagnostic one-shots are not armed on ordinary launch. No promotion or
FPS improvement is claimed.

## Other bounded findings and next task

Official Scum gadget loading uses ZIP_ONLY in ordinary execution; RAW_FIRST is
conditional on DevLua. Loose local Scum files therefore do not establish a normal
synced-content substitution or this incident's desync cause. Runtime DevLua state
was not probed. Contribution/intake details are in
`reports/run94-official-contribution-and-intake-20261001.md`.

The current source/resource/candidate batch is complete within its offline scope.
Visual decisions stay pending as requested. The user's later instruction now
lifts the Scav analysis pause solely for saved-data CPU reanalysis: connect the
89320 XP, 89330 rounding and 89331 repair/Turn evidence, without new captures,
engine builds or synced fixes.

Actual worker allocation: PIP/resource checks GPT-6 Sol/high; launcher/lifetime
audit GPT-6 Astra/high; archive/acceptance preparation GPT-6 Sol/high. HQ selected
GPT-6.1 Sol/high for integration coordination. Saved Scav reanalysis is separately
assigned GPT-6.1 Sol/ultra under the user's later explicit instruction.

## Matched visual execution update — 2026-10-01

At this checkpoint the candidate's stale managed overlay metadata was repaired and re-signed without engine/runtime/ASAR/Lua changes. Its then-current inventory was pinned by `artifacts/runtime/run94-canonical-integration-20261001/visual-policy-repair-receipt.json`, superseding the original assembly receipt. Four fresh matched image pairs on common aa9c content show the selection-removal trace absent in the candidate, but lower FPS, changed fighter range shape and changed minimap dimensions remain unresolved. Recent 31443 direct-script launch was blocked by preserved older dependency guards. See `reports/run94-matched-visual-execution-20261001.md`. No promotion.

## Subsequent offline parity follow-up

The selected 31443 archive's eight dependency guards were updated in the later
latest-managed-policy receipt. Submarine common firing arcs and the bounded
Decals/PIP revision/provider-lifetime corrections are now CPU-verified and
packaged in the same candidate. This supersedes the earlier version/provider
deferral only; broader Decals allocation policy and visual acceptance remain
pending. Direct official GitHub comparison is mandatory when suspicious, and
Windows/Linux graphical parity remains the goal without wholesale official NoGS
intake. The current inventory and evidence are in the follow-up linked at the top.

## Subsequent hidden Ultra comparison

The user's later background-only request was completed using a new, isolated
SDL-hidden sidecar. Four matched pairs on the selected 31443 content verify the
submarine sector visually, preserve the current fighter/PIP presentation and
confirm the three effective unsynced sources plus the corrected Decals version
API. See the comparison and its limits (project path `reports/run94-hidden-before-after-20261001.md`).
This is distinct from the older aa9c installed-app/candidate comparison above.
All trial processes exited, foreground checks found no owned foreground process,
the narrow execution grant is closed and protected app/preference inventories
are unchanged. Ordinary interactive acceptance and PIP lifetime/history scenarios
remain pending; no promotion follows.
