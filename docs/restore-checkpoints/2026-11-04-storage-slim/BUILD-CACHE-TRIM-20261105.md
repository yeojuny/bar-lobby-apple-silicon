# Regenerable build output trim — completed 2026-11-05

The human requested preserving current source and reducing regenerable build outputs/caches further. No source or product behavior was changed.

## Result

- Removed 7,253 exact generated leaves: 6,586,041,007 logical bytes / 6,601,965,568 reported allocated bytes.
- Project reported allocation decreased from about24.53GB to17.93GB.
- Whole-volume available bytes at deletion:133,622,620,160→140,223,655,936; observed+6,601,035,776. APFS sharing/snapshots/concurrent activity were not isolated.
- Current source/build-definition contents:181,948 files have the same aggregate per-file SHA-256 inventory before/after.
- All nonselected leaf metadata and actual launcher HEAD/index/status/diff matched.
- Formal1.0.3 and selected Small apps each retain their exact1,194 entries, file hashes, modes and links.

## Selection

Read-only Ninja target/compilation database inspections covered19 build graphs. Deleted compiler object/PCH outputs required both their primary source and recorded compiler to exist. Deleted static archives required a declared static-link rule and verified source provenance for every object input. Git-ignored Forge/Vite/electron-builder output under sources/bar-lobby/out, .vite and dist was also removed. Validated dSYM bundles and selected object dependency sidecars were regenerated-output candidates.

Largest reductions:
- Chobby build intermediates:3.807GB reported allocation.
- Primary Lobby build intermediates:2.118GB.
- Launcher out/.vite/dist:about0.508GB.
- Other graph-verified native intermediates and debug symbols:the remainder.

Small text Prefix.pch files are source, and were preserved. Downloaded _deps source trees, build.ninja/CMakeCache/recipes, generated source headers, original Git history, installed dependencies, toolchains, retained app payloads and final runtime libraries remain.

## Rebuild implications

The next native or launcher build must regenerate deleted intermediate/package output and will take longer. Static output provenance, source availability and compiler availability were checked; a clean/full product rebuild was not executed. Historical isolated-link recipes that assume shared objects already exist require rebuilding the appropriate recorded inputs first. Do not infer a new byte-identical baseline from the deletion.

No app/game/build, installation, renderer/default change or product Release/master/Homebrew update was performed. No additional execution or cleanup is queued.

## Remaining reported allocation

| Folder | GB | Main content |
| --- | ---: | --- |
| artifacts |6.35|Retained apps/release files, current dependency sources/runtime inputs, toolchains and source archives |
| build |5.45|Source snapshots, dependencies, Git history, build definitions and retained final libraries |
| sources |5.06|Working source, Git databases and installed Node dependencies |
| Other |1.07|Source/Git archival data, reference trees, Node toolchain, Markdown and tools |

Local exact records:artifacts/validation/build-cache-trim-20261104. The directory date denotes task start; completion is2026-11-05 in the client's timezone.
