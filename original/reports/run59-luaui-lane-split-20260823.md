# Run59 LuaUI lane split and legacy quarantine - 2026-08-23

## Decision

The Mesa/Zink, Vulkan Loader, MoltenVK, SDL3, and SPIR-V runtime remains shared. LuaUI and content overlays do not.

`bar-chobby` and `bar-lobby` now use separate immutable overlay roots and separate manifests. The launcher no longer recursively copies a shared LuaUI tree into writable user data.

## Regression owner

The previous package copied a cumulative 41-file overlay over both content lanes. Old pregame and menu files then called APIs not supplied by the selected content version. This caused faction/start readiness failure, Order menu removal, missing UI, and repeated stale-file risk.

## Quarantine policy

The old broad `thread-03-native-engine-candidate` content placement is preserved under `archives/legacy-shared-content-overlay-pre-run59-20260823`. Accepted graphics files are promoted into explicit lane roots; historical placement is no longer a packaging input.

Writable files are quarantined only when their SHA-256 matches a known file previously deployed by this project. Files with different hashes are treated as user-modified and preserved.

## Lane policy

`bar-chobby` receives only unsynced macOS GL4/NoGS visual adaptations. It receives no local LuaRules gadget.

`bar-lobby` receives its own copy of the GL4/NoGS overlay and may additionally carry the accepted Nano, Energy Explosion, Raptor Scum, and CUS material work.

Pregame, faction, Build menu, Grid menu, Order menu, FlowUI, Unit Stats, Pause Screen, and Map Edge overrides are excluded pending lane-local rebases.

No Recoil engine or synced Rapid content was built or modified by this split.
