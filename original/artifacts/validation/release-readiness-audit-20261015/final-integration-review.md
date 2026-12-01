# Independent final integration review — 2026-10-15

The reviewed validator and packaging changes are suitable for the next bounded packaging/functional-validation stage. **No open implementation finding remains in these reviewed deltas.** This does not certify a final app: its package identity, final notice lock and actual guarded validation results must still be bound and recorded. The user selected an unsigned experimental prerelease; notarization and broader unperformed qualification are not blanket blockers to preparing it.

Subsequent bounded reviews are complete in `security-dependency-review.md`, `portable-guard-review.md`, `renderer-ui-review.md`, `root-execution-binding-review.md`, and `signing-review.md`. They cover the implemented five-package security closure, repository-local existing guard (builder now `c716b8a8…`), final ordinary Chobby/renderer UI with the shared-loading P2 corrected, exact prepared runtime binding, and Electron44's actual non-hardened ad hoc metadata. The source identities below remain the original notice/filter/DMG review snapshot; those later reports bind subsequent changes. Actual final-app launch and native/GPU outcomes are still not inferred from any source review.

Review was read-only. No source/fixture change, test, native build, GPU execution, game, or app launch was performed by this reviewer. Existing implementation receipts were inspected, source and before/after diffs were read, and hashes were independently recomputed.

## Validator review and corrected finding

Final identities:

| Input | SHA-256 |
|---|---|
| `validation-bindings/completion.json` | `066c0a5fc32186baea65406691d252072349232bc546c3309d160dcda50fbd3b` |
| `tools/validate-r92-cost-epoch-packaged-gpu.py` | `b6f5c67c1a48b0c48ea8b498cd6e8aeb30dbf087f1476c74f8a4fe919d979114` |
| `tools/validate-r92-cost-epoch-presentation.py` | `4263ebb8e031adcf108cb24f99de412c19e386c89306b588fbce89883698344a` |
| `validation-bindings/native-shipping-invocation.json` | `7ae0b2080e28672452ccc1738f2705c7406bd5694719d8b21a2315c795d69b40` |

**Closed P2:** the original hidden validator broke out on a nonzero child exit but returned normally after writing `allPassed=false`; its caller could then set `complete=true`. The first reviewed adaptation retained that inherited gap (presentation hash `3ccac176bb795da71a0119104ce5bb04efeb005ea39b862b49ae2e1baa06afce`, completion `48304f2eb4586079179975d1f7f22c9fe156afa02b59b8c9771f2e37752ed9f4`). The final source adds exactly one assertion at presentation.py:75, **after** the existing outcome write: require `allPassed` and `framesPassed==16`. Failed/partial/timeout outcomes retain their receipt and now fail the enclosing batch; no retry or lower criterion was introduced. The prior source/receipts remain under `validation-bindings/hidden-acceptance-fix-before`. The separate 10-check static receipt covers false/partial/complete summary shapes; it is not a GPU result.

`--compiled-out` is explicit and defaults false. In compiled-out mode only diagnostic controller includes, arm/close callbacks, control-file/ACK setup and positive collector analysis are omitted. The six original offscreen arms remain: two Vulkan32 processes and four EGL8 processes, 96 cases total. All case-success assertions, four EGL pixel-digest comparisons, exact device/library UUID checks, unchanged-input checks, 45-second runtime bounds, first-failure behavior and existing sanitizer flags remain. Both hidden arms retain eight frames, prohibited activation, readback, native backend/completion expectations, no visibility, no activation and no foreground fallback.

Absence is tested against **valid opt-ins**, not a silently rejected epoch configuration. Offscreen Vulkan4/EGL4 ON use `r46-timeline-v1` with cost/batch/queue stats enabled; EGL3 ON uses `cost-minimal-v2` with all conflicting flags zero. Hidden Metal4 uses C1 and hidden Metal3 uses R46+stats. The original implementation's control-free validity conditions were inspected, and two existing macro1 CPU fixture receipts show actual output for these exact profiles. Shipping macro0 requires no capture, control, ACK, capture-analysis file or collector log. Results state `captureCoverageApplicable=false` and diagnostic absence; they do not treat missing counters as successful coverage. OFF arms explicitly zero the switches. The default positive epoch path remains intact.

The new native-binding strings were compared directly against both pinned historical invocation JSON parents. Native/group strings change only the output namespace and explicit `-DMVK_ENABLE_CUSTOM_DIAGNOSTICS=0`; prepared adds the same flag, final Ninja/manifest binding and rejection of contradictory definitions; batch selects the new mode and corrects capture-applicability metadata. Existing guard, timeout, sanitizer, ownership and lifetime predicates are unchanged. The original current native/prepared/group/ownership fixtures remain responsible for 31/6/23/10 checks; old incompatible r49 **CPU** fixture compilation is not reclassified as a pass.

Independently verified: all 77 current production headers match the actual build source manifest; all 10 reviewed diagnostic-exclusion source files retain their frozen hashes; raw build metadata, compile-definition receipt, staged package receipt and packaged library hashes match. The root build receipt records all 50 production translation units with explicit macro0. The initial pre-compile missing-marker check for three Objective-C files was retained and corrected before compile, not treated as successful verification.

- Revision/build digest: `0e7c41b9` / `0e7c41b9a5b13b82fc69000eff8a95796a4240c78a8a2e8243e0bc16516494dd`.
- Expected Vulkan UUID: `0e7c41b91b0202090000000100000000`.
- Raw library: `914c33887fdb2284dedbd67dd017d09e9661ed8adbad9015e7e789f8feb25d59`.
- Staged relocated/signed library: `aebf0df53fb655aa7e67cebf30fad2f6426694621aa06e028e06bc74240e5916`.

The raw and packaged hashes are intentionally different. The binding retains `identityResolved=false` and no final app path until the final Electron app exists. Root must bind every g.m/p.m/p.g.m reference, output directory, library hash, source manifest and app inventory to that app before using the existing whole-batch sequence. This static review does not claim actual new UUID activation or runtime acceptance.

## Pinned notices, 7zip filter and engine pin

Final reviewed source identities:

| File under `sources/bar-lobby` | SHA-256 |
|---|---|
| `packaging/pinned-bundled-assets.ts` | `e90d3adc1de90f1f3168d4e913a895b01bc93bb526df276c88d9b4d70b3dd5c1` |
| `tests/unit/main/pinned-bundled-assets.spec.ts` | `1ca3635528a2b359c9fa1d38cbe89030b451525775950bdfabc16272cd360db4` |
| `electron-builder.ts` | `55c608660179d279236877dba544352c45446a7863e2cb945983313865acdff4` |

The helper's sole notice delta adds `third-party-notices` to the mandatory entry set; it inherits the existing exact lock digest, complete directory hashing/mode/symlink rules and required-entry checks. The new tests reject changes to both notice map and license payload. This pins what is shipped; it does not by itself prove every attribution or historical binary source provider.

The actual installed app-builder-lib `getFileMatchers` concatenates global and platform patterns into the same matcher, matching the new tests' construction. Mac exclusions admit exactly the 7zip wrapper, package.json, license and `mac/arm64/7za`, preserve directory traversal into that path and exclude other platform payloads/unreviewed additions. The existing caller uses `path7za`; the wrapper resolves the selected platform/architecture accordingly. Non-Mac patterns are unchanged. The distribution receipt's 21 tests use the real matcher. Final packaged ASAR/unpacked placement, executable mode and extraction still need inspection; filter-unit success does not establish a working packaged executable.

The Lobby pin changes from historical `d5be037f…` to the separately reviewed SHIELD parity engine `794ced8b40960be6693acd7d17624bb99b120c1fa9890f09c367020523f2e53c`; Chobby stays `27fa06c6…`. The reviewed Lobby source/archive/raw/packaged relationship is documented separately in `lobby-shield-review.md`. Prior Chobby shield/game evidence is retained in its original scope, not transferred to the new Lobby binary.

Config history is explicit: the notice/filter suite originally recorded `c505bae7…`; the subsequent Lobby constant pin produced `12dff85e…`; the final `55c60866…` adds the separately authorized optional DMG layout/artwork reference. The DMG has the app plus an Applications link and `sign:false`; default Mac target remains `dir`, identity remains null, publish remains null. It does not silently publish, sign or install. No DMG execution/visual acceptance is claimed by this source review.

## Dependency repair and final release limits

The previous Tachyon type failure came from installed 1.21.0 against the already locked/source-declared 1.22.0. This reviewer independently verified the retained 1.22.0 archive's SHA-512 against the unchanged lock and all 15 regular package files against the installed tree, with safe package-relative archive names and no install hook. The repair did not change party.store or package/lock sources; it was a restoration of the locked graph. The later security update is a **separate** mutation, not covered by that proof.

The pre-security 143/143 installed/lock notice inventory is historical once the selected dependency corrections are applied. Regenerate notices and freeze their final digest/asset lock after that graph is verified. See `security-dependency-triage.md` for the bounded five-package correction and remaining advisory classifications. The implementation must respect the project's exact Node22.18.0 engine requirement; the first host26 install refusal was correctly retained without relaxing it.

No new blanket blocker is asserted for unsigned status, untested other operating systems, or unperformed long-session/NoGS/new-peer qualification. Those limits must remain visible, alongside original successful Scav/public-multiplayer/shield evidence and original slow/incomplete performance samples. Exact old libgcc provider provenance and historical build-input gaps remain real reproducibility limitations; a notice directory cannot turn them into a fully rebuilt source distribution. A final artifact may be described only as the exact experimentally validated package actually produced, with outstanding limitations, not a stable/fastest/all-safe release.
