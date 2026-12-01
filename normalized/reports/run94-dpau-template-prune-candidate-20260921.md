# Run94 DPAU exact-use template prune candidate — 2026-09-21

Status: **bounded CPU/source/package validation passed; separate candidate created and signed; not launched, accepted, promoted, or retargeted.**

## Outcome

- Protected input: `${PROJECT_ROOT}/artifacts/runtime/run94-gl4-remediation-20260920/BAR-run94-gl4-candidate.app`
- Final candidate: `${PROJECT_ROOT}/artifacts/runtime/run94-dpau-template-prune-20260921/BAR-run94-dpau-template-prune-candidate.app`
- Packaging entrypoint: `${PROJECT_ROOT}/artifacts/runtime/run94-dpau-template-prune-20260921/package-candidate.mjs`
- Exact evidence: `${PROJECT_ROOT}/artifacts/runtime/run94-dpau-template-prune-20260921/packaging-result.json`
- Candidate outer signature: ad-hoc, identifier `info.beyondallreason.lobby.run94`, no entitlements, CDHash `4323d1e0d102f4622f88df63abb114fd8a599340`.
- `codesign --verify --deep --strict` passed.

The candidate changes exactly these two unsynced LuaUI files and no other overlay path:

- `bar-lobby/LuaUI/Include/DrawPrimitiveAtUnit_NoGS_Mesh.lua`
- `bar-chobby/LuaUI/Include/DrawPrimitiveAtUnit_NoGS_Mesh.lua`

Both lane files are identical at SHA-256 `ef36f7f3f2bf2f196ad6ce621e1ab6502760c57f9d455583b0da06f97db5e275`.

## Source contract and preservation

Only exact numeric `0` disables the corresponding `USE_TRIANGLES`, `USE_QUADS`, `USE_CORNERRECT`, or `USE_CIRCLES` group. Nil, false, strings, unknown values, and nonzero numbers retain the group. `MAXVERTICES` is never used to infer shape ownership. Retained generators run in their original order with unchanged 12-scalar vertex records. Cache entries keep VBO and vertex count together. If all four groups are exact zero, the full legacy template is retained so the existing shader clips it; no zero-size VBO/caller contract is introduced.

The bounded in-memory Lua harness passed:

- legacy full template: 213 vertices;
- all 16 exact 0/1 masks;
- 16 unknown/nil/false/string/nonzero cases;
- retained stream byte-for-byte checks, counts, and cache VBO/count pairs;
- conservative all-four-disabled behavior.

Both Lua preimage and postimage pass syntax validation. The detached recipe passed check/apply/check, apply/restore, source drift, dependency drift, split-lane, app-target, and unrelated-target fail-closed cases.

## Current effect and performance boundary

The current bar-lobby inventory contains 16 consumers: `api_unit_tracker_gl4`, `gui_allySelectedUnits`, `gui_enemy_spotter`, `gui_flanking_icons`, `gui_ground_ao_plates_features_gl4`, `gui_ground_ao_plates_gl4`, `gui_rank_icons_gl4`, `gui_resurrection_halos_gl4`, `gui_selectedunits_gl4`, `gui_team_platter`, `gui_unit_energy_icons`, `gui_unit_firestate_icons`, `gui_unit_group_number`, `gui_unit_idlebuilder_icons`, `gui_unit_repeat_icon`, and `gui_unit_wait_icons`.

No current consumer assigns exact numeric `0` to an unused `USE_*` group; unused groups are mainly nil. Consequently this change is dormant with the current payload: it preserves current output and does not currently reduce submitted vertices. Consumer flags were deliberately not changed. No FPS, frame-time, stutter, memory, or smoothness improvement is claimed.

## Packaging preservation evidence

The package entrypoint pinned the input CDHash, `app.asar`, `Info.plist`, launcher, source-stage recipe, preimage/postimage, selected SDP, and five relevant official pool members before writing. It applied the source recipe only to a detached full overlay clone, copied the protected app to a new candidate, installed that full prepared overlay, and outer-signed only the new candidate.

Strict full-tree/file identity checks passed for:

- all 287 protected engine entries, including unchanged engine binary identities;
- all 321 runtime entries;
- all 124 overlay entries except the exact two allowlisted DPAU files;
- `app.asar` and `Info.plist`;
- selected SDP SHA-256 `693d5414543deefe5e4844bdba1db023e8918bb80e3745f45a7565a19ab8880a`;
- the compressed and decompressed identities of the five referenced official DPAU/shader pool objects.

Outer signing necessarily changed only `Contents/MacOS/BAR`'s embedded code-signature blob. Independent regular temporary copies were made, confirmed not to be hardlinks or symlinks, and had signatures removed. Their unsigned SHA-256 values were identical: `23ab1bfdbf461554bf8578ace4311467e6458e07bb8ab9090201c5e3d071ae27`. Identifier, format, team policy, and empty entitlements remained unchanged. Final deep strict signature verification was still required and passed.

## Corrected validation failures

The first source validation exposed one external integration-recipe comment accidentally captured at the file boundary. Hash and Lua syntax checks stopped all app work; only that line was removed, the expected preimage was restored, and no hash was relaxed. A later diagnostic-label correction changed no behavior.

The first packaging attempt reached a correctly signed separate candidate but then stopped because the validator treated the expected embedded launcher signature rewrite as executable-code drift. That attempt is preserved at `${PROJECT_ROOT}/artifacts/runtime/run94-dpau-template-prune-20260921/first-attempt/`. The final validator limits signature-stripped equivalence to the one main executable and retains strict full hashes for engine, runtime, overlays, `app.asar`, `Info.plist`, official content, and every other protected path.

## Explicit limits and rollback

No BAR.app/game/GPU run, visual comparison, frame-time/playability test, multiplayer simulation-desync acceptance, profiler, or diagnostic was performed. The root `BAR.app`, Run91, the prior Run94 input candidate, engine/runtime, settings, synced code/data, game commands/state, and official pool/SDP were not changed. The candidate was not promoted.

This entrypoint protects only this exact package path. It is not wired into an app-internal updater, launcher/ASAR content-update flow, old promotion script, or future content-number update. A future source/dependency identity mismatch will fail closed only when this entrypoint is explicitly used.

Rollback is to discard the separate final candidate and continue using the unchanged protected Run94 input app. The root app never moved.
