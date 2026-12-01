# Run91: macOS 27 toolchain follow-up

Date: 2026-09-10 KST

## Decision and outcome

The user chose macOS 27+ instead of retaining macOS 26.5 compatibility for the
latest development candidate. The isolated ARM64 `engine-legacy` target compiled
and linked successfully with deployment target 27.0 and process exit code 0.

New engine:
`${PROJECT_ROOT}/build/run91-recoil-engine-694e9df7-macos27/spring`

The final link no longer reported the previous engine-26.5/runtime-27.0 mismatch.
Duplicate static-library warnings remained. This records the build output, not
an independent binary inspection or runtime acceptance result.

## Toolchain

- Observed host: macOS 27.0, build `26A428`.
- Build-scoped `DEVELOPER_DIR`: `/Library/Developer/CommandLineTools`.
- C/C++ compilers: Command Line Tools Apple Clang
  `21.0.0 (clang-2100.3.34.2)`.
- Linker: Command Line Tools `ld` version `27037.1`.
- Explicit SDK: `/Library/Developer/CommandLineTools/SDKs/MacOSX27.0.sdk`.
- `MACOSX_DEPLOYMENT_TARGET` and `CMAKE_OSX_DEPLOYMENT_TARGET`: `27.0`.
- Recipe: `tools/build-run91-recoil-master.sh`.

The system-wide Xcode selection was not changed and no tools were installed.
The older Xcode compiler/linker/26.5 SDK remain available. The new build does not
mix that older linker with the Command Line Tools 27 SDK.

## Preserved inputs and scope

Recoil remains pinned to `694e9df7cf5068aef2cdebbf5e6587d539344001` with the same
19 recorded dependency pins and Run91 source patches. No engine source was
changed in this follow-up. CUS, explicit NoGS handling, SDL3/macOS integration,
Run85 buffer corrections, and the upstream floating-point policy remain as in
the first candidate.

The existing Run90 Mesa, SDL3, and OpenAL inputs already had a reported minimum
OS of 27.0 and were not rebuilt. Other dependencies were not all rebuilt or
independently inventoried here. A dependency supporting older macOS versions
does not prevent its use by a macOS-27-only engine; this report does not claim
that every library now has identical SDK or deployment metadata.

The previous 26.5-targeted candidate remains at
`build/run91-recoil-engine-694e9df7-xcode/spring`. Existing Run85/Run87 engines,
Run90 candidate apps, and the ordinary BAR.app were not replaced.

## Evidence and remaining work

- Build log: `artifacts/runtime/run91-recoil-master-20260910/logs/build-macos27.log`.
- Current result: `artifacts/runtime/run91-recoil-master-20260910/build-outcome-macos27.json`.
- Current binary pointer: `artifacts/runtime/run91-recoil-master-20260910/engine-build-complete.txt`.
- The original `build-outcome.json` is explicitly marked historical.

No test suite, independent artifact validation, engine execution, audio playback,
GPU/game execution, app promotion, or publishing was performed. No diagnostic
observer was armed and no runtime preference was changed.

Matching native AI libraries, required engine assets, and runtime dependency
closure still need packaging into a separate candidate app. This engine build
alone is not a self-contained BAR.app or evidence of public multiplayer
compatibility. The ordinary app does not become macOS-27-only until a separately
authorized packaging/promotion change adopts this candidate.
