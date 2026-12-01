# Run94 MoltenVK three-delta source candidate

**User scope correction, 2026-10-02:** graphics investigation did not authorize
this implementation. The source change is held; do not build or reuse it as
an accepted baseline. Preserved source-before backups and the patch describe
the exact change. See the correction at the top of [HQ status](hq-status.md).

Later same-day status: isolated build/signing and [both-lane runtime acceptance](run94-mvk-acceptance-20261002.md)
are complete. The candidate remains unpromoted. The source-stage record below
retains its historical scope and pending gates.

Date: 2026-10-02. Status: **source patched and checked; build held pending the shield comparison**. No app, engine, synced content, player settings, Mesa/Zink, Loader, SDL, or protected runtime was changed by this intake.

The single active editable MoltenVK tree is `build/run66-moltenvk-src-20260903` (base `4aaf714aa1b3e78e26ecfcefa9c75e9a576c500b`, with the Run67/Run92/Run93 retained corrections). Its four touched files were copied before editing to `backups/runtime/run94-moltenvk-three-delta-20261002/source-before/`; the original hashes and exact official comparison URLs at MoltenVK main `52aa21f54d7a84c5c441fc26359692b0980b384c` are in `reports/run94-moltenvk-three-delta-preflight-20261002.json`.

| Delta | Exact official source | Local effect |
| --- | --- | --- |
| #2839 query-pool lifetime | [commit `c0af3a5658ba03b6006fdeb14efd1b21b2ad91b2`](https://github.com/KhronosGroup/MoltenVK/commit/c0af3a5658ba03b6006fdeb14efd1b21b2ad91b2) | Retain a pool once when first registered in a command encoder; release it after the completion handler finishes its queries. |
| #2850 serializer fields | [commit `b17fb26a5db606f39f2f44bfa6d87ddbb7341d91`](https://github.com/KhronosGroup/MoltenVK/commit/b17fb26a5db606f39f2f44bfa6d87ddbb7341d91) | Add the two already-present SPIRV-Cross options to the cereal archive in official order and update expected padding counts 7→6, 29→24, 109→104. This changes shader-cache serialization identity. |
| Final #2819 execution barrier | [commit `9a339b611e1bfdf346db18afeee5200c7d8271b6`](https://github.com/KhronosGroup/MoltenVK/commit/9a339b611e1bfdf346db18afeee5200c7d8271b6) | Represent the empty Vulkan barrier list as `Execution` carrying source/destination stages, rather than a dummy zero-access memory barrier. The earlier #2819 stage tracking was already retained and was not replayed. |

The [source-only patch](../artifacts/validation/run94-moltenvk-three-delta-20261002/moltenvk-three-delta-source.patch) has SHA-256 `4e15292c1873b4ce2ba5629f1c740e30674be34eac20d324f68db213c929af18`. Its [checker](../artifacts/validation/run94-moltenvk-three-delta-20261002/check-source.py) passed: exactly the approved added/removed lines across four files, every added line present at the pinned official commit, official and backup file hashes verified, selected retained-patch markers present, and the pinned SPIRV-Cross header still declares both serialized fields. The patch also applied in a fuzz-free dry run against the four backed-up originals. This is a source check, not a compiled or GPU/game result.

For the later compile gate, test the **actual** production cereal serializer with pinned Cross and cereal: round-trip non-default values of both newly archived options, distinguish the archive bytes when each is toggled, and run the production archive-size/padding validation. Also check the production `Execution` barrier stores both stage masks, leaves access flags at zero, and reaches the stage-ordering path without being treated as a memory/resource barrier. A simulated refcounter would not establish query-pool callback lifetime; that remains a runtime/backend validation concern. These CPU checks are pending while compilation is held.

The separate [build input lock](../artifacts/validation/run94-moltenvk-three-delta-20261002/build-lock.json) records digest `0d680202aae523956bc61e63a7ff1d4d0b20dafec3e69086d95609c0269aafa4` (`MVK_GIT_REV=0d680202`). Its digest covers the complete prepared source tree and five separate dependency-tree manifests, the exact source patch, compiler/CMake binaries and versions, SDK identity, retained pins, build flags, and parent binary hashes. This prepared tree is not a Git checkout; the full file manifests establish its dirty state rather than an inferred clean commit. Recheck these inputs before compilation with the [hashing script](../artifacts/validation/run94-moltenvk-three-delta-20261002/hash-build-inputs.py). Use a **new** CMake build directory and install prefix, not the Run93 cache or package. The embedded SPIRV-Cross must be compiled with MoltenVK in that new directory, using retained pin `d029329bd164a3f38338d95ab56c74f27128a029` and existing Vulkan-Headers `6802bb4733b63ed5efd3adb308a6c885ef180ea1` (`VK_HEADER_VERSION 363`). No Cross revision or compiler-header update is required for these two existing option fields. Retain the existing SPIRV-Tools, SPIRV-Headers and cereal source overrides, `MVK_USE_METAL_PRIVATE_API=ON`, Release arm64/macOS 27.0 flags, and disabled tests. A distinct build/cache identity is required because #2850 changes archive layout even with the same Cross header.

The bounded later compile recipe, **not executed here**, is:

```sh
repo=${PROJECT_ROOT}
src="$repo/build/run66-moltenvk-src-20260903"
build="$repo/build/run94-moltenvk-three-delta-20261002"
stage="$repo/artifacts/runtime/run94-moltenvk-three-delta-20261002"
/opt/homebrew/bin/cmake -S "$src" -B "$build" -G 'Unix Makefiles' \
  -DCMAKE_BUILD_TYPE=Release -DCMAKE_OSX_ARCHITECTURES=arm64 \
  -DCMAKE_OSX_DEPLOYMENT_TARGET=27.0 -DCMAKE_INSTALL_NAME_DIR=@rpath \
  -DCMAKE_INSTALL_PREFIX="$stage/prefix" -DBUILD_TESTS=OFF \
  -DMVK_USE_METAL_PRIVATE_API=ON -DMVK_GIT_REV=0d680202 \
  -DSPIRV_SKIP_TESTS=ON -DSPIRV_SKIP_EXECUTABLES=ON \
  -DCPM_LOCAL_PACKAGES_ONLY=ON \
  -DCPM_SPIRV-Cross_SOURCE="$src/External/SPIRV-Cross" \
  -DCPM_SPIRV-Tools_SOURCE="$src/External/SPIRV-Tools" \
  -DCPM_SPIRV-Headers_SOURCE="$src/External/SPIRV-Headers" \
  -DCPM_cereal_SOURCE="$src/External/cereal" \
  -DCPM_Vulkan-Headers_SOURCE="$repo/build/run66-vulkan-headers-src-20260903"
/opt/homebrew/bin/cmake --build "$build" --parallel 3
/opt/homebrew/bin/cmake --install "$build"
```

Before invoking that recipe, recheck the source patch and lock, free space, and the parent app hashes. Bound newly generated build/install files to 6 GiB; stop and retain logs if growth approaches that cap. Package only the built MoltenVK dylib into an APFS clone of `artifacts/runtime/run94-canonical-integration-20261001/BAR-canonical-resource-candidate.app`, whose retained Chobby engine currently hashes `2339edaa15d165ffd45fe3c3429ef150958407296906997692c834ae1b1ea0e3`; **do not** clone the shield-fix test app. Relocate/sign the new dylib and app envelope as in the accepted Run93 recipe, then verify both engines, Mesa/Zink, Loader, SDL, content, settings, closure, install name, signatures and all other payload hashes against that canonical parent. The same MoltenVK runtime is shared by the Chobby and bar-lobby lanes. Runtime/GPU acceptance remains pending parent orchestration.
