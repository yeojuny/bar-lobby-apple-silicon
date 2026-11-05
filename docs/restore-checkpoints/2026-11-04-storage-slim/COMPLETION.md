# Lean storage retirement completed — 2026-11-04

The human approved keeping formal v1.0.3, selected v1.0.4 Small, current development inputs, Markdown history and actual source/patch history. Historical rollback/milestone and experiment executables, raw validation outputs and intermediate data were retired under that policy.

## Outcome

- 450,643 selected leaves retired: 41,425,315,699 logical bytes; their reported allocations were 42,568,523,776 bytes.
- 1,298 Markdown files moved out of obsolete app bundles and preserved byte-for-byte. Other Markdown remains local.
- Both retained apps have exactly the same 1,194 file/link entries before and after, including file SHA-256 and modes.
- Current source/build protection metadata and launcher HEAD/index/status/diff matched before/after. Active experimental source was not promoted or reverted.
- No app/game/build, installation, product Release, master or Homebrew update was performed.
- This project's reported allocation changed from 66.81GB to about 24.53GB. These are filesystem allocation sums, not unique APFS physical usage.
- Whole-volume available bytes immediately before deletion: 99,535,437,824; after the main deletion: 130,153,316,352. Observed increase: 30,617,878,528 bytes. After retiring this task's verified transfer copies, the next observation was 130,680,442,880 bytes.
- APFS sharing/snapshots and concurrent whole-volume activity were not isolated. A separate earlier analysis observed 64,244,232,192 available bytes; the intervening increase before deletion is not attributed to this retirement.

## Code preservation first

Source checkpoint: d7ca65557495849b4330cf8786717dc149fda9cd.

Before deleting originals, 41 new checkpoint files were anonymously downloaded and verified (347,080,597 bytes), all 44,731 source chunks were checked, and 287,195 source-content records were reconstructed and hashed. Ten existing published source references reuse their versioned hashes and prior publication verification; this was not a new download of every old release wrapper.

The checkpoint includes the ICB repair, ICB preparation and Recoil indirect-argument patches. A scoped restore-helper check reconstructed the robustness patch byte-for-byte. Private settings/locations and opaque Git/source archives without an established mapping stay local. This preserves source/content history; original historical binary/game/log replay and gzip bitstream reproduction are intentionally not promised.

## What remains

- Formal v1.0.3 app, current packaging assets and v1.0.3 release assets.
- Selected Small candidate app.
- Current launcher, primary/Chobby/graphics sources, build environment, necessary referenced inputs, tools and reference repositories.
- Markdown history, original Git databases, unresolved source archives and actual user/private data.

The project-wide final directory scan found no directory named .deps or ending in .deps. Generated historical object/static-library/debug-symbol/font-cache and similar outputs were included in the retired selection. Current build dependency inputs remain available.

Local completion and exact selection records are under artifacts/validation/storage-slim-20261104. Old reports and recipes can refer to retired paths; their original conclusions and qualifications remain historical records. No further cleanup or runtime execution is queued.
