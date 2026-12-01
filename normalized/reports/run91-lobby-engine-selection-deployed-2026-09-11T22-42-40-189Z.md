# Run91 candidate lobby: engine-selection mismatch repaired

Completed (UTC): 2026-09-11T22:42:41.705Z

The renderer default still referenced 2026.06.08, while the candidate main process exposed
2026.09.10-0-g694e9df7 as its selectable macOS engine. The renderer therefore failed to
find its default and left selectedEngineVersion unset, triggering the generic
engine/game download prerequisite warning despite the installed native payload.

## Applied correction

- Changed only the pinned renderer default to the actual Run91 engine ID.
- Repacked the existing candidate ASAR without rebuilding or replacing its main process bundle.
- Updated Electron ASAR integrity metadata and ad-hoc signed the candidate app.
- Updated the Run91 packaging recipe to patch both main and renderer defaults from the same VERSION.
- Retained the restored native engine, NoGS overlays, latest shared libraries, official downloads and isolated profile.
- Preserved CFBundleName and helper app identities; no ordinary BAR.app changes.

## Limits

- No app/game launch, test, post-deployment inspection or visual acceptance was performed.
- An already open lobby continues to run its loaded JavaScript until restarted.
- The separate legacy spring-headless checksum-warmup code is unchanged by this renderer-only repair.

## Locations

- Candidate: ${PROJECT_ROOT}/artifacts/runtime/run91-recoil-master-20260910/BAR-run91-macos27-candidate.app
- Pre-change candidate backup: ${PROJECT_ROOT}/backups/apps/run91-lobby-engine-selection-2026-09-11T22-42-40-189Z/BAR-run91-macos27-candidate.app
- Deployment outcome: ${PROJECT_ROOT}/artifacts/runtime/run91-recoil-master-20260910/lobby-engine-selection-2026-09-11T22-42-40-189Z/deployment-outcome.json
