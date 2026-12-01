# RUN62 UNIT STATS RUNTIME ANCHOR FIX

Date: 2026-08-24

## Symptom

- The `i` key appeared to do nothing while the rest of the UI was healthy.
- Runtime log: `Failed to load: gui_unit_stats.lua ... Unit Stats compatibility anchor is missing`.

## Root cause

The compatibility delegate tried to match the complete source text of
`buildTextDlist()`. The Unit Stats implementation loaded from the live archive
was logically compatible but did not have byte-for-byte identical formatting
and function text. The delegate aborted before the widget could register its
actions, so this was not an input/key-binding failure.

## Accepted correction

- Keep loading the lane's current `VFS.ZIP_ONLY` Unit Stats implementation.
- Locate `local function buildTextDlist()` and the next
  `local function renderPanelToTexture` boundary.
- Replace only that function region with the accepted direct-text R2T path.
- Replace `gl.CallList(textDlist)` when present.
- Fail closed if direct text is absent or the stale display-list call remains.
- Apply the same translation-layer correction independently to `bar-lobby` and
  `bar-chobby`; do not share synced content or freeze the historical full widget.

## Permanent guard

**NEVER ANCHOR UNIT STATS COMPATIBILITY TO THE COMPLETE FUNCTION BODY.**

Archive updates may change whitespace or unrelated implementation details.
Patch stable function boundaries and verify semantic invariants instead.

## Promotion

- Contract: 2 lanes, 5 protected delegates, passed twice.
- Active app: `sources/bar-lobby/dist/mac-arm64/BAR.app`.
- Rollback app: `backups/runtime/20260824T002123/BAR.app`.
- No engine rebuild and no synced-content modification were performed.

