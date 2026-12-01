# RUN62 PIP, Order Menu, and Building Grid Recovery

Date: 2026-08-24

## Scope

This pass repairs three unsynced LuaUI loading paths shared by the independent
bar-lobby and bar-chobby lanes. It does not rebuild the engine, alter synced
content, or modify the immutable Run54 recovery point.

## Changes

### Order Menu

The lane-local delegate now locates the gl.CreateTexture(...) options table by
call structure instead of matching one exact upstream expression. It replaces
only the width and height arguments with the accepted always-2x R2T allocation.

If upstream changes that call structure again, the delegate logs the mismatch
and runs the official widget unchanged. Order Menu must not disappear merely
because an optional text-quality transform no longer matches.

### PIP

The existing lane-local NoGS PIP implementation is preserved. Its two early
Spring.Utilities calls are now guarded because gui_pip2.lua and
gui_pip_minimap.lua can include the shared implementation before that helper
table is populated.

This stops the first-line failure from cascading through PIP, PIP2, and PIP
Minimap. The large PIP source remains isolated technical debt; it should only be
converted to a smaller structural delegate after the restored path is stable.

### Building Grid

The nonfunctional analytic-triangle override was removed from both active lane
manifests and the accepted delegate contract, then retained under
artifacts/run62-withdrawn-building-grid-20260824 for provenance. Its source
anchor no longer matched upstream, so it never replaced the official
implementation.

Both lanes now use the official BAR Building Grid widget again. This restores a
known rendering path but does not claim to solve general line aliasing: the
runtime still reports 0x MSAA and MoltenVK does not advertise smooth-line
support.

### NoGS wording

GeometryShadersUnsupported = 1 is recorded as the RUN62 implementation choice
used to satisfy the established macOS NoGS-first policy. The exact config key
was not itself an older policy clause.

## Lane integrity

- bar-lobby: unsynced UI/runtime repair only
- bar-chobby: identical unsynced UI/runtime repair; synced content untouched
- Engine binary: unchanged
- Run54: untouched
- Widget Selector font discovery: deferred until these higher-impact paths are stable

## Next runtime observations

- Order Menu should load even if the 2x transform cannot be applied.
- PIP/PIP2/PIP Minimap should no longer fail on missing Spring.Utilities.
- Building Grid should come from the official BAR archive.
- Remaining jagged lines should be treated as an MSAA/translation-stack issue,
  not patched by another fragile widget-source replacement.
