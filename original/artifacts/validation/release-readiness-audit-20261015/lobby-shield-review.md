# Independent Lobby SHIELD parity review — 2026-10-15

No actionable finding in the narrow source/build change or packaged engine relocation. This supports including the checked conversion in the unsigned experimental candidate. It does not transfer historical Chobby gameplay results into new Lobby multiplayer evidence. I made no production edits, builds, test runs or game launches; I inspected the source and existing receipts, independently hashed the raw/package artifacts, and compared their sections with the existing static inspection helper.

## Source and arithmetic

`build/run91-recoil-src-694e9df7/rts/Sim/Units/Scripts/UnitScript.cpp:5,1227–1233` adds one include and replaces only the SHIELD_POWER getter's unchecked float-to-int conversion. The helper at `ShieldPowerToCob.h:9–20` is byte-identical to accepted Chobby SHA `340bc76192641378b565076cdf940a183c212682b53b7ed9af7e4dcb422ba52e`. Float multiplication followed by inclusive −2³¹ / exclusive +2³¹ bounds avoids an out-of-range C++ conversion; NaN fails the ordered check. Overflow/nonfinite results return INT_MIN, matching the helper's explicit masked-x86 value policy. Valid results retain truncation toward zero. This is a returned-value policy, not a claim of identical floating-point exception flags.

The missing-shield `-1` return at 1230–1231 and setter at 1720–1724 are unchanged. No shield update, unit choice, Lua state or simulation timing path changes. UnitScript SHA is `5091a7626dcfd2c005966e20480b0e488cbd137a60560886df1a6884aaefdcbc`. The 9055-before/9056-after source manifests have exactly these two content-hash differences.

One inherited manifest size field is stale: CFontTexture.cpp has the same SHA `18d830a7…` before/after, but the old record says 46033 bytes while the refreshed record and actual file say 46780. I independently checked the actual hash/size. Root traced this to the earlier incremental font recipe updating the hash without its size field. The original before record remains preserved. This is a nonsemantic metadata correction, not hidden source drift; the companion JSON records it explicitly.

The actual Lobby object compile command uses Clang ARM64/C++23, `-O2 -ffp-contract=off -frounding-math`, without fast-math or finite-math-only. The unchanged existing CPU fixture `artifacts/validation/run94-shield-power-20261002/shield_power_cpu.cpp` (`ebaa0f44…`) was compiled with those relevant arithmetic flags for ARM64, x86-64 run through Rosetta, and ARM64 float-cast-overflow sanitizer. All three logs end with `failures=0`. Its 19 explicit inputs cover ±zero, fractions, threshold neighbors, valid limits, overflow, infinities and NaN; it separately checks the COB threshold branch. The x86 run compares explicit CVTTSS2SI; the ARM run retains the original 43700 saturation-discrepancy assertion.

## Pinned provider, archive and package identity

Initial preparation stopped before mutation when Homebrew FreeType had changed. The first direct packaged-provider rebind produced section drift and remains preserved. The later link-only copy normalized metadata of the already packaged FreeType; its unchanged-source baseline reproduced the **entire original raw engine** byte for byte: `e0eeae6c260384e3307d85430d0278c3e781fb87476296c4f1763eb8249749b1`, independently hashed. This supports the bounded link-provider rebind without accepting an unrelated runtime dependency upgrade. Actual packaged FreeType remains `f84403f1268b79b3c9c9a5792140ea262bf5c5db2252c6fde5d7cb4597fbc331`; the normalized link-only copy has its own identity.

The exact UnitScript object was recompiled and replaced in the preserved archive, then the symbol index regenerated. The manifests retain 154 occurrence-keyed object payloads in the same order (155 archive entries counting the index); only UnitScript.cpp.o changes, from `97cfc023…` to `9cfc3a70…`. Every other object payload matches. The 450 ordered normalized link-input records differ only in the two references to that engineSim archive. Unrelated potentially stale archive members were not rebuilt.

New raw engine SHA: `151ddc79223c5a999c2c7fe5320ba890abfac009eccc82f59a5e4d90c3bb4988`.

New staged packaged engine SHA: `794ced8b40960be6693acd7d17624bb99b120c1fa9890f09c367020523f2e53c`.

Both were independently hashed. All 17 section records and payload hashes match between raw and relocated package using `tools/run87_static_closure.py`'s existing read-only section inspector. The package receipt records local relative dependency paths, 101 closure edges and a verified signature. This is not Developer ID/notarization acceptance. Ordinary app bytes were not changed by this stage. Preserve the source/raw/package mapping and local patch provenance even when the engine's protocol version stays the same.

## Evidence limits

Historical 84 numeric shield values matched between the accepted Chobby candidate and the retained official x86 Windows engine under CrossOver/Rosetta. Preserve that evidence in its original scope, along with actual past Scav/public multiplayer evidence. The new CPU/source/package evidence adds no new Lobby game, peer checksum, full-session or native Windows hardware result. Final app integration and authorized runtime qualification remain separate; this review requests no new benchmark.

The companion JSON pins all reviewed receipts and independently compared source/link/archive manifests, including the corrected size metadata. Original failed preparation/provider attempts remain retained.
