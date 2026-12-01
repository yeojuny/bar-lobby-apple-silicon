# Run94 reversible storage retirement: link-safe first stage

Date: 2026-09-28

## Result

The user approved the proposed cleanup but explicitly requested a careful check that connected/original files would not also be removed. This stage moved five historical comparison-data directories into a same-filesystem quarantine. It did not permanently delete anything.

- Operation: `quarantine-1790630278337`.
- Moved regular-file allocated footprint: 9,110,048,768 bytes, approximately 8.48 GiB.
- Space reclaimed by this operation: **0 bytes**. This is reversible isolation, not completed disk-space recovery.
- No app/engine binary replacement, game/GPU execution, settings migration, Keychain action, or public publishing occurred.
- No source file contents or link targets in the moved data were rewritten. Directory entries were moved with `rename`; no recursive removal or symlink-following mutation was used.

## Exact moved scope

The quarantine preserves these workspace-relative paths beneath `archives/storage-retirement-20260928-link-safe/quarantine/`:

1. `artifacts/validation/run94-official-ui-parity-20260925/before/assets`
2. `artifacts/validation/run94-official-ui-parity-20260925/after/assets`
3. `artifacts/runtime/run89-building-preview-engine-ab-20260909/control`
4. `artifacts/runtime/run89-building-preview-engine-ab-20260909/run87`
5. `artifacts/runtime/run89-building-preview-engine-ab-20260909/state-master`

The parent folders were not moved or deleted. The before/after state directories, logs, baseline adapter, comparison apps, background diagnostic app, source evidence, reports, and CPU regression inputs remain at their original paths outside this exact scope. Evidence contained inside the Run89 state copies remains intact in quarantine rather than being discarded.

The old capture/background workflows that expect the before/after private assets must restore or deliberately recreate those private data copies before reuse. They must not be silently redirected to mutable user assets. The current ordinary Lobby/Chobby launch paths do not use the retired comparison-data paths in the inspected filesystem links.

## Findings that required care

- The three Run89 data copies contain 162 symlinks in total.
- Nine of these point outside their owning copy, to three distinct targets: Apple Color Emoji, Hiragino Sans GB, and FreeSansBold inside the existing root-linked BAR.app.
- The external font targets were left in place. The link entries moved with their historical directories; the targets were not traversed for any mutation.
- No regular-file hardlinks were found in the five candidates, and no inode-sharing hardlinks to the inspected protected trees were found.
- No incoming filesystem links into these candidates were found in the scoped inventory. The transaction additionally inspected intermediate symlink hops before moving.
- No open-file or process-command references to the five candidates were found by the scoped process checks at the time of the operation.
- The inventory recorded 36 pre-existing broken links across its broader scope. They were not repaired or reclassified as cleanup damage.

## Before/after protections

The operation compared the moved trees' file-entry metadata and raw symlink text before and after the rename. It also checked the protected trees, external targets, and existing outside link resolutions. These are filesystem checks, not a game-playability or byte-for-byte full-content validation claim.

| Protection | Outcome |
| --- | --- |
| Five moved tree metadata digests | Unchanged |
| Ten protected tree metadata digests | Unchanged |
| 838 existing outside link resolutions | Unchanged |
| Three external font target identities/metadata | Unchanged |
| Root BAR.app symlink text and resolved target | Unchanged |
| Permanent deletion | Not performed |

The ten protected areas cover the supported current app, the UI candidate, ABI fallback, determinism comparison app, root-linked dist app, canonical LuaUI overlays, current Lobby engine source/build inputs, and the live `BAR-Run91/state` and `BAR-Run91/assets` directories.

## Inspection limits

- Candidate and protected-tree walks used `lstat` and did not traverse symbolic-link targets as directories.
- The broad workspace link enumeration excluded `node_modules`, `.git`, `.venv`, and `__pycache__`; protected runtime/user-data trees were inspected separately without those exclusions.
- Filesystem links and process references were inspected. Arbitrary Finder aliases outside the inspected scope, dynamically constructed application paths, inaccessible processes, or future uses of old scripts are not certified absent.
- APFS shared extents are different from ordinary hardlinks. The recorded allocated footprint is not a guarantee of future physically reclaimable bytes.

## Recovery

The preserved operation helper has only quarantine and restore modes. It has no deletion/purge mode.

```sh
node ${PROJECT_ROOT}/archives/storage-retirement-20260928-link-safe/move-and-restore.mjs --restore
```

Restore refuses to overwrite a newly created source directory, rejects mismatched directory identities or tree metadata, and does not merge data. The restore action has been supplied but was not run, since that would undo the requested isolation. The synchronous rename journal also preserves the original and destination paths if manual recovery is needed after interruption.

## Evidence

- `archives/storage-retirement-20260928-link-safe/preflight.json`
- `archives/storage-retirement-20260928-link-safe/quarantine-1790630278337.jsonl`
- `archives/storage-retirement-20260928-link-safe/quarantine-1790630278337-result.json`
- `archives/storage-retirement-20260928-link-safe/move-and-restore.mjs`

No automatic purge is scheduled or armed. Actual space reclamation remains a separate irreversible step; it must not be described as already completed by this quarantine operation.
