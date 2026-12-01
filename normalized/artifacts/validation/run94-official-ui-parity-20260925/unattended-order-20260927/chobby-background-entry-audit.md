# Unattended-first work order and Chobby boundary audit

Date: 2026-09-27 (local). Scope: preserve the user's foreground work and the accepted default app.

## Revised order

1. Finish the isolated PIP rewind correctness/per-seek complexity correction with CPU-only actual-code tests. This work can run without a game window.
2. Review the bounded correction against shared-history ownership v4 and the service-only module environment. Only then update the candidate's generation recipe, both overlays, metadata and static package checks. Preserve rollback.
3. Keep any game resource check limited to the already qualified private Lobby path, with no foreground input and with its prohibited-policy and foreground guards intact. Do not repeat the already completed twelve-cycle ownership run unless a relevant change requires it.
4. Defer direct Chobby gameplay until its separate detached process lifetime has a complete nonactivation and cleanup qualification. Testing a different engine through the ordinary launchScript API alone is not end-to-end Chobby acceptance.
5. Defer controlled FPS comparisons while the user is doing unrelated foreground work. Deterministic CPU operation counts and bounded memory checks are useful now; uncontrolled background FPS is not a valid speedup claim.
6. Keep visual before/after acceptance and default-app promotion last. Never retarget the protected baseline on the strength of CPU-only results.

The rewind candidate work is assigned to the existing GPT-6 Sol/high task in the isolated history-correction directory. This audit does not certify that unfinished candidate.

## Why the existing Chobby guard was too late

GameAPI (project path `sources/bar-lobby/src/main/game/game.ts`) performs the following inside launchChobby before calling launchNativeEngine:

- Resolve and verify the multiplayer engine.
- Prepare Chobby configuration and settings.
- Ensure the menu/game content and engine-version menu addon.
- Start a detached loopback helper on macOS.

The old private diagnostic guard rejected quitLobbyAfterSpawn inside launchNativeEngine. That prevented the final engine spawn but did not prevent earlier preparation or the helper process. It was therefore not a sufficient deny-all background Chobby boundary.

The normal Chobby path deliberately exits the visible Lobby parent and leaves detached processes running. The qualified Lobby guard expects that private parent to remain alive with prohibited activation policy. Simply disabling that guard, or permitting the detached branch, would invalidate the noninterference condition.

The ordinary launch/launchScript path also hard-codes the bar-lobby overlay lane. Merely passing the 2026.07.04 engine string does not switch it to the official-content Chobby path.

Native engine environment builder (project path `sources/bar-lobby/src/main/config/native-engine-runner.ts`) explicitly selects the lane and controls whether bundled assets or only engine support enter the data path. A future Chobby check must exercise the real lane/content boundary, not infer it from an engine version or common PIP bytes.

These observations are source/control-flow evidence, not a new live Chobby test.

## Correction completed here

Only the private diagnostic builder and resulting private clone were changed. A pinned, unique launchChobby method header is now guarded before its first original statement whenever BAR_PARITY_BACKGROUND=1. The later native-engine guard remains as defense in depth.

The builder uses the pinned production ASAR hash and accepts only the known previous private main preimage. It rejects changed or ambiguous method signatures. The previous builder was saved in this directory.

The existing qualified nonactivation fix remains: prohibited is not followed by dock.hide, is reaffirmed on ready, and is gated/monitored before the game. Existing audio, SDL, private-directory, fullscreen and focus protections remain.

## Checks and limits

- Node syntax and full generated main compilation passed.
- The actual patched method header and guard prelude were executed in an isolated Node VM. With background mode true, the guard threw before the preparation sentinel; with it false, the sentinel was reached. No Electron, download, native process or game was executed by this probe.
- The builder completed its ASAR inventory, allowed bundle delta, protected engine/runtime/overlay identity and strict signature checks.
- Builder receipt (project path `artifacts/validation/run94-official-ui-parity-20260925/unattended-order-20260927/clone-guard-verification.json`).
- No GUI/game/GPU execution was performed for this audit.
- The prelude control is deliberately not claimed as full Chobby API execution or end-to-end gameplay acceptance.
- Production launcher source/ASAR, engine binaries, synced content, user's profile and default runnable app were not modified.

