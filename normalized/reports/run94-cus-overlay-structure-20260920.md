# CUS overlay structure and repair boundaries

Date: 2026-09-20. Status: structure investigated; repair not applied.

The user authorized fixing CUS and asked to inspect the structure first. This
stage used existing logs/source caches and bounded reads of the canonical
overlay, packaging tools, and exact official Rapid objects. No game, test,
compiler, validation script, signing operation, runtime edit, or settings change
was performed. Only this report and the regression timeline were updated.

## Central finding

The current canonical CUS fragment has **no remaining unique macOS/NoGS rendering
change** relative to the selected official fragment. It is a redundant frozen
copy that now suppresses official fixes. Retiring this replacement is preferable
to preserving it and adding only the missing engine-uniform marker.

This finding applies specifically to `cus_gl4.frag.glsl`. It does not justify
removing other NoGS overlays, disabling CUS, changing synced logic, or replacing
the engine/runtime stack.

## Two independent input chains meet at VFS

```text
Official BAR game package, selected separately from the app RUN
  |
  +-- official cus_gl4.lua
  |     +-- defaultMaterialTemplate.lua
  |     |     +-- VFS.LoadFile(cus_gl4.vert.glsl)
  |     |     +-- VFS.LoadFile(cus_gl4.frag.glsl)
  |     +-- LuaShader.CheckShaderUpdates
  |           +-- substitute engine-uniform marker
  |           +-- compile the assembled shader
  |
  +-- matching official shader files
                ^
                | local same-path fragment can replace this input
                |
Repository source overlay
  -> separately packaged app overlay
  -> selected bar-lobby or bar-chobby lane in engine data directories
  -> local cus_gl4.frag.glsl, independently frozen

After shader assembly:
  Recoil OpenGL -> Mesa/Zink -> Vulkan Loader -> MoltenVK -> Metal
```

The material template's first two lines call VFS.LoadFile with only the shader
path, without an explicit mode argument. This is not ZIP_ONLY delegation. A data
directory listing alone is not proof of every engine/VFS precedence rule; the
same-path replacement, source mismatch, and recorded compiler errors together
establish the relevant incompatibility.

## Concrete owners and copies

| Layer | Location or identity | Role |
| --- | --- | --- |
| Managed source | `sources/bar-lobby/bundled-assets/macos-luaui-overlays/` | Input used by the generic promotion tool |
| Latest/polishing lane | `bar-lobby/modelmaterials_gl4/templates/cus_gl4.frag.glsl` | Full frozen fragment copy |
| Content-pure lane | `bar-chobby/modelmaterials_gl4/templates/cus_gl4.frag.glsl` | Identical full frozen fragment copy |
| Lane membership | Each lane's `manifest.json` | Includes the fragment at line 55 for bar-lobby and line 52 for bar-chobby |
| Packaged copy | App `Contents/Resources/bundled-assets/macos-luaui-overlays/` | Separate files; source edits do not update an existing app |
| Official inputs | BAR-Run91 assets `packages/` and `pool/` | Content can change while the app still says Run91 |

The two canonical fragments have SHA-256
`8fe9fed12ebe68e1f33c6a2ba6305c6d28bc279eb541686b40ea0a0252249072`.

The cached Run94 Chobby profile specifies engine `2025.06.24` and Rapid alias
`byar:test`. This is not evidence that Chobby and the latest/polishing lane have
actually run the same content snapshot. Preserve their distinct engine/content
policies while removing only a proven redundant presentation override.

## What is actually different in the fragment

The exact official compressed objects inspected were:

- Content 31251 fragment: MD5 `e2eb97d350538a4a888fb498d8bf5e8e`.
- Content 31357 fragment: MD5 `4a6d84dd25cfbf789da6f75e34e2a5eb`.
- Shared material template: MD5 `5b854af4b60966ba1cbcc2dbf40bf6e9`.

Compared with current official 31357, the local fragment differs only in:

1. Missing `//__ENGINEUNIFORMBUFFERDEFS__` and its blank separator, at official line 4.
2. Missing the official pregame charring comments and `charAmount *= step(0.5, simFrame)`, at official line 930.
3. Equivalent `float healthMix=0.;` versus `float healthMix = 0.0;`.
4. Comment spelling, punctuation, and contractions.

There is no local geometry-stage replacement, unique primitive strategy, or
other macOS-specific computation hidden in this fragment. Other files own the
required NoGS corrections and must remain untouched by this repair.

With the redundant fragment retired, older official content can use its own old
assembly method and matching fragment, while newer official content uses the
new marker-based pair. A permanently copied latest fragment would merely move
the same maintenance hazard to a newer snapshot.

## Why existing safeguards missed it

The cached actual app main-module code checks the lane manifest schema, lane
name, safe relative paths, and whether listed files exist. Its legacy-file
quarantine hashes known old loose files and preserves unrecognized files. It
does not compare the chosen game package's CUS assembly contract with the
packaged fragment.

`tools/verify-macos-luaui-contract.mjs` checks file inventory, selected protected
delegate anchors/size, forbidden frozen widgets, and Chobby purity prefixes.
The canonical accepted contract does not protect CUS source-assembly coherence.
The script was read, not executed.

The generic promotion tool at
`tools/promote-macos-luaui-overlays.sh` defaults to
`sources/bar-lobby/dist/mac-arm64/BAR.app`, copies the **whole** managed overlay
tree, runs its guard, and signs the app. It is not a narrow CUS updater and was
not run.

The managed lane manifests still say `Run75-local-instance-compaction-20260908`;
the accepted contract says Run64. Current packaged Run91/Run94 overlays contain
later changes and different placement policy. These stale labels do not prove
every source payload is old, but they establish that this source bundle is not
a reconciled latest-runtime recipe. Blind whole-tree promotion risks restoring
retired behavior or overwriting later fixes.

## Bounded repair plan

1. Remove only the redundant CUS fragment replacements and their manifest entries from both managed lanes; record official archive ownership explicitly.
2. Add a narrow packaging prohibition against reintroducing that full fragment. Keep this separate from shader compilation or gameplay acceptance.
3. Stage the same retirement in a separate candidate based on the designated current runtime, without promoting the old whole-source overlay bundle.
4. Preserve the protected Run91 app, root app target, engine binaries, graphics libraries, other CUS/NoGS presentation corrections, user settings, AA/SS, HUD, and safe-area policy.
5. Keep source repair, explicitly authorized static/compilation checks, and explicitly authorized actual BAR.app acceptance separate. Do not call file removal proof of successful rendering.

No engine or graphics-library rebuild is implied by this repair. Packaging,
signing, runtime target selection, and launch remain later steps; none was
performed during structure inspection. Broader overlay drift from the global
audit is a separate backlog, not permission to rewrite every overlay now.

## Related evidence

- CUS regression timeline (project path `reports/run94-cus-regression-timeline-20260920.md`)
- Global settings audit (project path `reports/run94-official-settings-global-audit-20260920.md`)
- Overlay audit (project path `reports/run94-official-settings-audit-overlays-20260920.md`)
- [Official assembly change, PR #9061 commit](https://github.com/beyond-all-reason/Beyond-All-Reason/commit/bf7395d526ebcb604208575afa0dd8dce8e1ac8d)
