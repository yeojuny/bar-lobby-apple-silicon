# Historical engine source consolidation — 2026-11-05

Fifteen old release-preparation engine archives (905,441,767 bytes) repeated the
same source trees with small version-specific changes. Their source contents are
preserved as a canonical v1.0.3 source archive plus a verified delta collection.
The product's current source trees and its formal1.0.3 / selectedSmall apps are
outside this retirement. This checkpoint changes storage only.

Keep these files together: `restore-engines.py`, `engine-source-catalog.json.gz`
and `engine-source-deltas.zip`. The canonical input is the existing published
`BAR-1.0.3-sources.tar.gz`, SHA256
`61ae84d7e6da5b4fe758f6d5cd97239902c1c88dd3c56914b313b2634bda4ac1`.
Its existing local copy remains at
`artifacts/runtime/release-v1.0.3-20261018/release-assets/BAR-1.0.3-sources.tar.gz`.

```
python3 restore-engines.py --wrapper /path/to/BAR-1.0.3-sources.tar.gz --list
python3 restore-engines.py --wrapper /path/to/BAR-1.0.3-sources.tar.gz \
  --archive recoil-lobby-01efdf4-1.0.2.tar.gz --output /path/to/new-source-tree
```

The catalog stores exact per-file hashes, modes, types, link targets, additions
and deletions for 135,978 historical entries. The source pack contains188 unique
changed file contents; all are text and were checked for private absolute paths
and recognizable credential patterns. All fifteen reconstructed source-tree
projections match their input trees. Restoration preserves source bytes and
permissions, not the original gzip/tar bitstream, owners or timestamps. A clean
build, runtime equivalence or gameplay acceptance is not claimed.

Separately, the local launcher node_modules tree is compacted into one verified
`artifacts/validation/further-slim-20261105/dependencies.tar.gz` backup. It contains
all63,877 leaves, including Electron dist, native outputs, dependency Markdown and
the manually supplied ARM64 sevenzip tool. This dependency/binary cache stays
local and is not part of this GitHub source publication. Restore from
`sources/bar-lobby` with:

```
tar -xzf ../../artifacts/validation/further-slim-20261105/dependencies.tar.gz
```

The next launcher build must first restore this tree. This exact restore needs
no network. Alternatively a deliberate clean install uses the retained
package-lock, but its equivalence to local modifications is not assumed. Current
source, package files and lockfile are unchanged. Native tools are not executed,
and no app/game/build/install, product Release/master/Homebrew or automation is
changed by this checkpoint. Cleanup requires remote byte readback before the
historical full archives are removed.

Two older compressed Git bundles (220,173,629 bytes) also duplicate retained
Git repositories. Their593 and280,419 complete pack objects were indexed and
verified present in the kept repositories; existing local branches retain each
commit, and both commits were read from public GitHub. See LEGACY-GIT-RECOVERY.json.
Original compressed bundle bitstreams are retired; Git objects and history remain.
The first outside-repository index checks failed and were preserved locally;
corrected checks within each retained repository passed without importing objects.
