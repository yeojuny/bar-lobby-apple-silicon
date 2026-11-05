# Metal4 ICB preparation — 2026-10-25

Source implementation, CPU/static checks, isolated native builds and a separate signed package are complete. Final independent source, CPU and package reviews passed their stated static scopes. This is not GPU acceptance or a performance result.

The human requested preparing step2 through implementation and a separate build/package, stopping immediately before actual execution. No app, game, Metal device, Vulkan probe, candidate library load or performance run is authorized in this preparation. `bar-2` remains paused. The selected app is Small; the cumulative experimental parent is the completed Batch app.

## What changes

The Batch engine keeps indexed multi-draw arguments in GPU storage. Existing native Metal4 MoltenVK still encodes individual draw records on the CPU. The new optional path dispatches a GPU kernel that writes one ICB command for each record, then issues one ICB execution request for that group. No neighboring Vulkan commands are merged or reordered.

This is a MoltenVK graphics-translation experiment. It is not a demonstrated regression introduced by the port or a shared BAR/Recoil bug, and it is not evidence of a Windows/Linux user defect. Current official MoltenVK `5189f8de86ec365860f63bf1da736815cfaea5cd` still iterates the indexed indirect records. Related PR2481 is unmerged; PR2740 was closed unmerged. The patch is local and depends on the port's existing native Metal4 path; it is not a published or directly applicable upstream PR.

The source directory has no Git checkout. Exact Small source pins, retained eight preimages, the qualified raw library and the current dependency/toolchain manifest establish the local base. The historical Run66 commit `4efa64888a77eb552d298573016b52a11266ff66` is not presented as the current source HEAD. See `origin-review.json` for pinned official-source references and limits.

## Deliberately limited first path

- Default off. Only the exact process environment `MVK_CONFIG_METAL4_ICB=1` enables it, together with the existing native Metal4 choice. No launcher default or product setting changes.
- One indexed-indirect group,2–256 records,16/32-bit indices, point/line/triangle lists. GPU argument bytes never come back to the CPU.
- Ordinary rasterizing stages, no DrawID dependency, zero divisor, multiview, primitive conversion/restart, active query/timestamp boundary, enabled robust2/pipeline robustness, external shader writes or uncertain buffer/attachment alias proof.
- Any original memoryless attachment rejects the new path, even if a backing override exists. This conservative rule prevents a newly introduced render→compute→render split from discarding attachment contents. Existing paths remain available.
- The ICB inherits pipeline, buffers, dynamic vertex strides and depth/raster state. Each group receives separate ICB and argument storage, retained through submission completion. Only immutable support functions/pipelines are cached.
- Each slot is reset, argument order and base-instance/base-vertex bits are preserved, and a64-bit index-capacity check precedes index-pointer formation. Invalid Vulkan index intervals reset to no-op; this is not an implementation of robust index OOB semantics.
- Existing indirect-conversion input visibility/store/restart handling plus an explicit compute→graphics barrier is used. Once a selected-path failure occurs, native encoding aborts; it does not replay potentially emitted work.

Independent review found and closed two design omissions before native compilation: dynamic vertex-stride support on the ICB descriptor and memoryless-attachment exclusion. Their review history and prior CPU/patch projections are preserved.

## Execution-free validation

The actual eligibility helper passed16,438 CPU assertions, fresh-process environment tests passed33 assertions, and the extracted actual MSL body passed580 assertions over248 mock invocations with ASan/UBSan. MSL3.2 and4.0 offline compilation passed. These are CPU/mock/compiler results, not GPU tests.

The final patch applies to the retained preimages and reconstructs all10 product source files exactly. Independent integration and CPU/source reviews passed their stated scopes. Container API compilation issues (iteration, size access and const qualification) were corrected without changing the design. Review addenda record the exact compatibility edits against the earlier reviewed source.

Build preparation errors in linker-input classification and lexical dependency-path normalization, plus the first native candidate compile errors, are retained in their distinct attempt directories. The final isolated builds use the existing dependency graph and separate outputs; they never overwrite shared objects, raw libraries, CMake/Ninja state or the Small/Batch apps. All baseline rebuilds reproduce the qualified Small `__TEXT,__text` section exactly. Earlier preserved attempts also reproduced the whole raw library; the final baseline differs in generated call stubs and link metadata, so whole-binary identity is not claimed. `baseline-binary-delta.json` and `baseline-bind-review/review.json` identify569 changed load instructions selecting between two GOT slots that both bind the same `libobjc/_objc_msgSend` symbol. All five inspected dyld metadata views match apart from displayed filenames. This is neither a changed import order nor merely a signing difference; whole-binary or unrestricted runtime equivalence is not claimed. Final candidate/package receipts and independent output review confirm readiness for separately authorized runtime validation.

## Prepared package

- App: [metal4-icb-preexecution-20261025/BAR.app]($WORKSPACE/artifacts/runtime/metal4-icb-preexecution-20261025/BAR.app). Displayed version1.0.3; localv1.0.4 experimental designation, not a new release.
- Selected Small and the tested Batch comparison app are unchanged. Both are retained: Small is the human-selected baseline, Batch isolates the incremental ICB comparison, and this new app has not run.
- Both engine binaries and launcher executable code are unchanged from Batch. The shared MoltenVK is replaced, so both Lobby and Chobby are within the potential runtime scope. Neither has step2 runtime acceptance.
- The inherited Chobby lane checksum was stale in both parent apps. Frozen full inventories and actual bytes matched; the new candidate corrects that single checksum5416…→f965…. Original apps are untouched. This does not establish when the old metadata became stale.

| Check | Result |
|---|---|
| Actual policy / environment CPU assertions |16,438 /33 passed |
| Actual MSL body CPU mock |580 assertions /248 invocations passed, ASan+UBSan |
| Offline Metal compiler |MSL3.2 and4.0 passed |
| Native affected translation units |28 baseline +28 candidate, separate outputs |
| Small baseline code section |`__TEXT,__text` exact; generated stub distinction reviewed separately |
| Exact patch reconstruction |10 product source files matched |
| Package inventory / dependency closure |1194 entries /211 edges |
| Nested strict code signature |Passed |
| Protected source/build/Small/Batch inputs |Exact before/after |
| App / game / GPU execution; candidate library loading |0 /0 /0; none |

Raw candidate SHA256: `06f2f30c9b7460ad7e3dd6abb45856ff5e8f801ee5cb02ec3e62b1071c2377e6`. Packaged MVK SHA256: `67614fd2ed087f1dc8b756a750144ab896f1edf8f475afc935c3fa62671753fd`. Raw/package `__text`: `6e6e7e77818017807c3e81f75fbc39771fb4a198ee12bd753b620259a0af9982`. The four app deltas are the MVK library, release-input lock, enclosing executable signature and code-resource signature. Signing/relocation did not change candidate executable code.

## What remains unproved

Actual Metal runtime compilation, ICB execution, inherited argument tables, GPU synchronization/lifetime, signed negative-baseVertex pixels and image parity remain untested. CPU mocks and offline compilation cannot establish these. The real game's eligible draw share is also unmeasured; DrawID-consuming draws take the existing path. The inspected active `ModelVertProgGL4.glsl` uses location6 `instData` and `3DModelVAO::Submit` supplies `batchedBaseInstance`, so the entire model path cannot be dismissed as necessarily DrawID-dependent. LuaVAO caller shaders vary, and the final gate share could still be zero. Earlier step1 DrawID=true fixture passes do not establish ICB coverage or step2 fallback acceptance; step2 must route these draws to the existing path and still needs runtime verification.

Fewer host draw messages do not guarantee higher FPS. Fresh ICB/container allocation, compute dispatch, render-pass splitting and barriers add cost. Step1's short battle result did not demonstrate a speedup; it is not reused as step2 performance evidence.

The deferred plan requires positive ICB route evidence and strict GPU pixel checks for index widths, offsets/strides, signed baseVertex, baseInstance, zero records, order, dynamic strides and repeated submissions, plus excluded-path fallbacks. Only after those checks and separate execution authorization should the same20-second battle be compared. Nothing is queued to launch automatically.

Evidence: `artifacts/validation/metal4-icb-preexecution-20261025/`.
