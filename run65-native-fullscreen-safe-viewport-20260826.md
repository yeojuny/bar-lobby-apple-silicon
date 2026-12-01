# Run65 Native Fullscreen and Safe Viewport

Date: 2026-08-26

## Objective

Make both BAR lanes enter real macOS fullscreen from the engine loading screen,
while keeping game rendering and mouse input inside the notch-safe area.

## Display contract

- Current panel mode: 1512x982 logical pixels.
- Default game viewport: 1512x950 logical pixels.
- The 32-pixel top notch inset scales proportionally for other fullscreen modes.
- The selected safe resolution is mapped to the matching physical fullscreen mode.
- Run64 1x drawable behavior is preserved.
- No whole-world Retina 2x framebuffer was introduced.

## Shared engine behavior

- macOS uses SDL native fullscreen rather than a borderless normal window.
- Fullscreen mode enumeration accepts either the physical display mode or its
  notch-safe viewport equivalent.
- Rendering viewport and mouse coordinates are clamped to the safe game area.
- Mouse warps account for the safe viewport top offset.
- The same runtime correction is present in bar-lobby and bar-chobby.
- No synced BAR content or simulation logic was changed.

## Builds

| Lane | Engine identity | Toolchain | Result |
|---|---|---|---|
| bar-lobby | 2026.06.08 | AppleClang ARM64 | linked |
| bar-chobby | 2025.06.24 | GCC 16.2 ARM64 C/C++ plus AppleClang Objective-C++ | linked |

bar-chobby keeps STREFLOP_NEON, SYNCCHECK, sse2neon and -ffp-contract=off.
GCC 16.1 remains a historical reproducibility toolchain, not a permanent
version ceiling.

## Promotion

- Active app: sources/bar-lobby/dist/mac-arm64/BAR.app
- Candidate archive: artifacts/runtime/run65-native-fullscreen-20260826
- Pre-promotion engine/config backup: backups/runtime/run65-pre-native-fullscreen-20260826-091402
- Default launch settings: Fullscreen=1, XResolution=1512, YResolution=950
- The modified app was ad-hoc signed after promotion.

## Preserved invariants

- Run54 is untouched and remains the full recovery point.
- CUS GL4 stays enabled.
- Run57 explicit NoGS policy stays intact.
- Run64 MSAA, official supersampling, build-square and 1x drawable policy stays intact.
- bar-chobby synced-content purity stays intact.

## Acceptance still required

- Loading screen remains true fullscreen with no menu bar or Dock.
- Game image occupies the 1512x950 safe area on the 1512x982 panel.
- Mouse interaction does not escape into the notch-only strip.
- Alternate listed resolutions remain fullscreen and receive a proportional safe area.
- Both bar-lobby and bar-chobby start and enter a game.
- GCC 16.2 bar-chobby online simulation sync has not yet been established by an
  end-to-end cross-platform checksum run. The previous binary is in the backup above.

## Black notch strip correction

Runtime acceptance showed that the 32-point safe strip was excluded correctly,
but world-coloured pixels remained in the unused top portion of the full display
drawable. Both lanes now scissor-clear only that top band to opaque black
immediately before EGL presentation. Color and scissor state are saved and
restored; R2T, MSAA, the game viewport and the 1x drawable are unchanged.

The building grid did not regress in this fullscreen change. Run64's unique-edge
widget remained active with GL.LINES width 1.0 and one submission per shared edge.
The screenshot used a large footprint with mixed official build statuses:
blocked edges are red and open edges are green, so it differs from an all-open
small-building preview.

- Pre-correction engine backup: backups/runtime/run65-pre-black-notch-20260826-092413
- Corrected candidate archive: artifacts/runtime/run65-native-fullscreen-black-notch-20260826
