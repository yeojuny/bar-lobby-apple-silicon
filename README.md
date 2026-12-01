# Historical BAR macOS reports with portable project references

This archival copy was prepared at 2026-12-01T20:25:15+00:00. It includes 23 completed historical reports dated 2026-09-10 through 2026-10-13 from before the v1.0.3 packaging cutoff.

Project-relative references appear as plain text or use the shell variable `${PROJECT_ROOT}`. The original technical text and reference targets can be reconstructed using the historical checkout root supplied privately by its owner. The catalog records source modes and UTC modification times, normalized byte counts and hashes, and reversible edits. Dates taken from filenames have day precision unless an explicit timestamp is present. A missing filename date uses the filesystem time, as marked in the catalog.

Download manifest.json and restore.py from the same immutable commit. Give the tool the full archive commit and an unused local destination. The checkout root must match the path spelling in the historical files. No root is embedded in the archive.

```sh
python3 restore.py --commit <full-archive-commit> --project-root "$PROJECT_ROOT" --destination <new-scratch-directory> --verify-originals <private-original-verification.json>
```

The optional private verification catalog compares original hashes after reconstruction. Without it, the tool verifies the publicly stored normalized bytes and reports that original hash verification was skipped. Historical instructions describe the circumstances on the dates shown.

| Document date | Normalized report |
| --- | --- |
| 2026-09-10 | [reports/run91-macos27-toolchain-20260910.md](normalized/reports/run91-macos27-toolchain-20260910.md) |
| 2026-09-11 | [reports/run91-lobby-engine-selection-deployed-2026-09-11T22-42-40-189Z.md](normalized/reports/run91-lobby-engine-selection-deployed-2026-09-11T22-42-40-189Z.md) |
| 2026-09-20 | [reports/run94-cus-overlay-structure-20260920.md](normalized/reports/run94-cus-overlay-structure-20260920.md) |
| 2026-09-20 | [reports/run94-gl4-app-integration-20260920.md](normalized/reports/run94-gl4-app-integration-20260920.md) |
| 2026-09-21 | [reports/run94-dpau-template-prune-candidate-20260921.md](normalized/reports/run94-dpau-template-prune-candidate-20260921.md) |
| 2026-09-22 | [reports/run94-zink-vertex-input-0011-build-20260922.md](normalized/reports/run94-zink-vertex-input-0011-build-20260922.md) |
| 2026-09-25 | [reports/run94-chobby-20260704-static-preflight-2026-09-25T06-45-28-983Z.md](normalized/reports/run94-chobby-20260704-static-preflight-2026-09-25T06-45-28-983Z.md) |
| 2026-09-27 | [artifacts/validation/run94-official-ui-parity-20260925/unattended-order-20260927/chobby-background-entry-audit.md](normalized/artifacts/validation/run94-official-ui-parity-20260925/unattended-order-20260927/chobby-background-entry-audit.md) |
| 2026-09-27 | [reports/run94-pip-resource-background-acceptance-20260927.md](normalized/reports/run94-pip-resource-background-acceptance-20260927.md) |
| 2026-09-28 | [reports/run94-storage-retirement-link-safe-20260928.md](normalized/reports/run94-storage-retirement-link-safe-20260928.md) |
| 2026-09-29 | [reports/scav-animation-startbuilding-signal-mask-20260929.md](normalized/reports/scav-animation-startbuilding-signal-mask-20260929.md) |
| 2026-09-30 | [reports/scav-native-background-replay-launch-20260930.md](normalized/reports/scav-native-background-replay-launch-20260930.md) |
| 2026-10-01 | [reports/run94-canonical-resource-integration-20261001.md](normalized/reports/run94-canonical-resource-integration-20261001.md) |
| 2026-10-02 | [reports/run94-moltenvk-three-delta-source-20261002.md](normalized/reports/run94-moltenvk-three-delta-source-20261002.md) |
| 2026-10-04 | [reports/metal4-r44-texture-cache-findings-20261004.md](normalized/reports/metal4-r44-texture-cache-findings-20261004.md) |
| 2026-10-04 | [reports/metal4-r51-ownership-execution-20261004.md](normalized/reports/metal4-r51-ownership-execution-20261004.md) |
| 2026-10-05 | [artifacts/validation/r65-independent-review-20261005/astra-review.md](normalized/artifacts/validation/r65-independent-review-20261005/astra-review.md) |
| 2026-10-05 | [reports/scav-whole-replay-frame-profile-20261005.md](normalized/reports/scav-whole-replay-frame-profile-20261005.md) |
| 2026-10-05 | [reports/scav-whole-replay-run95-r58-metal3-20261005.md](normalized/reports/scav-whole-replay-run95-r58-metal3-20261005.md) |
| 2026-10-06 | [artifacts/validation/r67-astra-allocator-sharing-design-20261006/recording-review.md](normalized/artifacts/validation/r67-astra-allocator-sharing-design-20261006/recording-review.md) |
| 2026-10-08 | [reports/r82-zink-copy-region-independent-review-20261008.md](normalized/reports/r82-zink-copy-region-independent-review-20261008.md) |
| 2026-10-09 | [artifacts/validation/r94-metal3-metal4-performance-review-20261009/measurement-review.md](normalized/artifacts/validation/r94-metal3-metal4-performance-review-20261009/measurement-review.md) |
| 2026-10-13 | [artifacts/validation/r92-group-hit-validity-game-battery-20261013/report-blocked-original.md](normalized/artifacts/validation/r92-group-hit-validity-game-battery-20261013/report-blocked-original.md) |
